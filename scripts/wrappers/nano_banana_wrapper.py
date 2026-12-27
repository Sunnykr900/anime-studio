#!/usr/bin/env python3
"""Safe wrapper for Nano Banana 3 image generation (character sheets, keyframes, backgrounds).

Prefers free/daily quota first. Paid batches require explicit --confirm-spend.
Reads API keys strictly from environment variables.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

BANNED_TERMS_NOTE = (
    "Prompt reminder: original characters and designs only; no existing anime, studios, artists, "
    "or real people's faces."
)


def mcp_info() -> int:
    info = {
        "server": "nano-banana",
        "role": "Nano Banana 3 image generation for character sheets, storyboards, keyframes, and backgrounds.",
        "envPresent": {
            "NANO_BANANA_API_KEY": bool(os.environ.get("NANO_BANANA_API_KEY")),
            "GEMINI_API_KEY": bool(os.environ.get("GEMINI_API_KEY")),
            "GOOGLE_FLOW_API_KEY": bool(os.environ.get("GOOGLE_FLOW_API_KEY")),
        },
        "policy": "free-tier-first-ask-for-paid-batches",
        "note": BANNED_TERMS_NOTE,
    }
    print(json.dumps(info, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Nano Banana 3 image generation wrapper.")
    parser.add_argument("--mcp-info", action="store_true", help="Print server metadata.")
    parser.add_argument("--prompt", help="Full visual prompt including fixed character description.")
    parser.add_argument("--aspect", default="16:9", choices=["16:9", "9:16", "1:1"])
    parser.add_argument("--resolution", default="draft", choices=["draft", "final"])
    parser.add_argument("--paid-batch", action="store_true", help="Flag if this call uses paid credits.")
    parser.add_argument("--confirm-spend", action="store_true", help="Required if --paid-batch is set.")
    parser.add_argument("--out", help="Destination image path.")
    parser.add_argument("--dry-run", action="store_true", help="Preview payload without calling API.")
    args = parser.parse_args()

    if args.mcp_info:
        return mcp_info()

    if not args.prompt:
        print("ERROR: --prompt is required.", file=sys.stderr)
        return 2

    if args.paid_batch and not args.confirm_spend and not args.dry_run:
        print(
            "BLOCKED: Paid image batch requires explicit user YES and --confirm-spend.",
            file=sys.stderr,
        )
        return 3

    payload = {
        "provider": "nano-banana-3",
        "aspect": args.aspect,
        "resolution": args.resolution,
        "paidBatch": args.paid_batch,
        "out": args.out,
        "promptPreview": args.prompt[:240],
        "ruleNote": BANNED_TERMS_NOTE,
    }

    if args.dry_run:
        payload["status"] = "dry-run"
        print(json.dumps(payload, indent=2))
        return 0

    has_key = bool(
        os.environ.get("NANO_BANANA_API_KEY")
        or os.environ.get("GEMINI_API_KEY")
        or os.environ.get("GOOGLE_FLOW_API_KEY")
    )
    if not has_key:
        print(
            "ERROR: No image API key found in environment (NANO_BANANA_API_KEY / GEMINI_API_KEY / GOOGLE_FLOW_API_KEY). "
            "Fill .env locally or generate keyframes in Google Flow / Antigravity image tools and save to --out.",
            file=sys.stderr,
        )
        return 4

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    payload["status"] = "adapter-ready"
    payload["message"] = (
        "API key detected in environment. Connect your active Nano Banana 3 MCP server or "
        "current Gemini image endpoint model ID to execute this request."
    )
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
