#!/usr/bin/env python3
"""Wrapper for Google AI Studio (Gemini API): reference analysis, script writing, and QA checks.

Reads GEMINI_API_KEY strictly from environment variables.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
from pathlib import Path
from typing import Any


def mcp_info() -> int:
    info = {
        "server": "ai-studio",
        "role": "Reference video frame analysis, 5-beat script drafting, and static image QA checks.",
        "envPresent": {
            "GEMINI_API_KEY": bool(os.environ.get("GEMINI_API_KEY")),
        },
        "policy": "free-tier-first",
    }
    print(json.dumps(info, indent=2))
    return 0


def call_gemini_rest(prompt: str, images: list[Path], model: str) -> dict[str, Any]:
    import requests  # optional dependency

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set in environment.")

    parts: list[dict[str, Any]] = [{"text": prompt}]
    for img_path in images:
        mime = "image/png" if img_path.suffix.lower() == ".png" else "image/jpeg"
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        parts.append({"inline_data": {"mime_type": mime, "data": b64}})

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    resp = requests.post(
        url,
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
        json={"contents": [{"parts": parts}]},
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()


def main() -> int:
    parser = argparse.ArgumentParser(description="Google AI Studio (Gemini API) wrapper.")
    parser.add_argument("--mcp-info", action="store_true", help="Print server metadata.")
    parser.add_argument("--prompt", help="Instruction prompt.")
    parser.add_argument("--image", action="append", default=[], help="Optional image file(s) to inspect.")
    parser.add_argument("--model", default="gemini-2.5-flash", help="Gemini model name (check current list).")
    parser.add_argument("--dry-run", action="store_true", help="Preview request without sending.")
    parser.add_argument("--out", help="Optional output file path.")
    args = parser.parse_args()

    if args.mcp_info:
        return mcp_info()

    if not args.prompt:
        print("ERROR: --prompt is required.", file=sys.stderr)
        return 2

    image_paths = [Path(p) for p in args.image]
    for p in image_paths:
        if not p.is_file():
            print(f"ERROR: image not found: {p}", file=sys.stderr)
            return 2

    if args.dry_run:
        print(
            json.dumps(
                {
                    "status": "dry-run",
                    "model": args.model,
                    "images": [str(p) for p in image_paths],
                    "promptPreview": args.prompt[:240],
                },
                indent=2,
            )
        )
        return 0

    try:
        data = call_gemini_rest(args.prompt, image_paths, model=args.model)
    except Exception as exc:
        print(f"ERROR: AI Studio call failed: {exc}", file=sys.stderr)
        return 3

    text_out = ""
    candidates = data.get("candidates", [])
    if candidates:
        parts = candidates[0].get("content", {}).get("parts", [])
        text_out = "\n".join(p.get("text", "") for p in parts if "text" in p)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text_out + "\n", encoding="utf-8")
        print(f"Wrote response to {out_path}")
    else:
        print(text_out or json.dumps(data, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
