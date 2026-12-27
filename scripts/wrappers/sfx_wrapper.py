#!/usr/bin/env python3
"""Safe wrapper for SFX, ambience, and background music (free library first, ElevenLabs optional).

Reads API keys strictly from environment variables.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path


def mcp_info() -> int:
    info = {
        "server": "sfx",
        "role": "Sound effects, ambience beds, risers/impacts, and music (free library first).",
        "envPresent": {
            "SFX_API_KEY": bool(os.environ.get("SFX_API_KEY")),
            "ELEVENLABS_API_KEY": bool(os.environ.get("ELEVENLABS_API_KEY")),
            "SFX_LIBRARY_DIR": bool(os.environ.get("SFX_LIBRARY_DIR")),
        },
        "policy": "free-library-first (check licence before posting)",
    }
    print(json.dumps(info, indent=2))
    return 0


def search_local_library(query: str, lib_dir: Path) -> list[str]:
    if not lib_dir.is_dir():
        return []
    q = query.lower().strip()
    matches: list[str] = []
    for p in sorted(lib_dir.rglob("*")):
        if p.is_file() and p.suffix.lower() in {".wav", ".mp3", ".ogg", ".flac", ".m4a"}:
            if not q or q in p.name.lower() or q in str(p.parent).lower():
                matches.append(str(p))
    return matches[:25]


def main() -> int:
    parser = argparse.ArgumentParser(description="SFX / ambience / music wrapper.")
    parser.add_argument("--mcp-info", action="store_true", help="Print server metadata.")
    parser.add_argument("--query", help="Search term or sound description.")
    parser.add_argument("--out", help="Optional output copy destination.")
    parser.add_argument("--provider", default="library", choices=["library", "elevenlabs"])
    parser.add_argument("--confirm-spend", action="store_true", help="Required for paid SFX generation.")
    parser.add_argument("--dry-run", action="store_true", help="Preview only.")
    args = parser.parse_args()

    if args.mcp_info:
        return mcp_info()

    if not args.query:
        print("ERROR: --query is required.", file=sys.stderr)
        return 2

    if args.provider == "library":
        lib_dir_str = os.environ.get("SFX_LIBRARY_DIR", "")
        lib_dir = Path(lib_dir_str) if lib_dir_str else Path("assets/sfx-library")
        matches = search_local_library(args.query, lib_dir)
        result = {
            "provider": "library",
            "libraryDir": str(lib_dir),
            "query": args.query,
            "matches": matches,
            "licenceReminder": "Always verify royalty-free/CC licence terms before publishing.",
        }
        if args.out and matches and not args.dry_run:
            out_path = Path(args.out)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(matches[0], out_path)
            result["copiedTo"] = str(out_path)
        print(json.dumps(result, indent=2))
        return 0

    if not args.confirm_spend and not args.dry_run:
        print(
            "BLOCKED: Paid SFX/Music generation requires explicit user YES and --confirm-spend.",
            file=sys.stderr,
        )
        return 3

    print(
        json.dumps(
            {
                "status": "dry-run" if args.dry_run else "adapter-ready",
                "provider": "elevenlabs",
                "query": args.query,
                "out": args.out,
                "keyPresent": bool(os.environ.get("SFX_API_KEY") or os.environ.get("ELEVENLABS_API_KEY")),
                "note": "Verify current ElevenLabs SFX/Music API endpoint before executing paid calls.",
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
