#!/usr/bin/env python3
"""Safe wrapper for Google Flow video generation (Omni Flash 1.2 / Veo 3.1 Lite).

Enforces AGENTS.md Rule 1 (Ask before spending): paid video calls are blocked
unless --confirm-spend is passed explicitly for that single call.
Reads keys strictly from environment variables.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

RATES = {
    "omni-flash-1.2": 4.0,
    "veo-3.1-lite": 8.0,
}


def mcp_info() -> int:
    info = {
        "server": "flow",
        "role": "Key action video shots (3-15s) via Google Flow or optional local Wan/LTX backend.",
        "models": list(RATES.keys()),
        "envPresent": {
            "GOOGLE_FLOW_API_KEY": bool(os.environ.get("GOOGLE_FLOW_API_KEY")),
            "GOOGLE_FLOW_BASE_URL": bool(os.environ.get("GOOGLE_FLOW_BASE_URL")),
            "LOCAL_VIDEO_BACKEND": bool(os.environ.get("LOCAL_VIDEO_BACKEND")),
        },
        "policy": "paid-ask-first (one explicit yes pays for one call)",
        "note": "Check current Google Flow model names and credit rates before calling.",
    }
    print(json.dumps(info, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Google Flow video shot wrapper.")
    parser.add_argument("--mcp-info", action="store_true", help="Print server status metadata.")
    parser.add_argument("--prompt", help="Motion/action prompt describing the shot.")
    parser.add_argument("--keyframe", help="Starting keyframe image path.")
    parser.add_argument("--duration", type=float, default=4.0, help="Duration in seconds (3-15).")
    parser.add_argument("--model", default="omni-flash-1.2", choices=list(RATES.keys()))
    parser.add_argument("--resolution", default="draft", choices=["draft", "final"])
    parser.add_argument("--out", help="Destination video path.")
    parser.add_argument("--dry-run", action="store_true", help="Estimate credits and preview request only.")
    parser.add_argument(
        "--confirm-spend",
        action="store_true",
        help="Required after the user explicitly says YES to THIS single paid call.",
    )
    args = parser.parse_args()

    if args.mcp_info:
        return mcp_info()

    if not args.prompt:
        print("ERROR: --prompt is required.", file=sys.stderr)
        return 2

    if not (3.0 <= args.duration <= 15.0):
        print("ERROR: Flow action shots must be between 3 and 15 seconds.", file=sys.stderr)
        return 2

    est_credits = round(args.duration * RATES[args.model], 2)
    plan = {
        "provider": "google-flow",
        "model": args.model,
        "resolution": args.resolution,
        "durationSec": args.duration,
        "estimatedCredits": est_credits,
        "keyframe": args.keyframe,
        "promptPreview": args.prompt[:180],
        "out": args.out,
    }

    if args.dry_run or not args.confirm_spend:
        plan["status"] = "blocked-awaiting-user-yes" if not args.confirm_spend else "dry-run"
        plan["message"] = (
            f"Estimated {est_credits} Flow credits for ONE {args.duration}s {args.model} ({args.resolution}) clip. "
            "Ask the user for explicit YES, then re-run with --confirm-spend."
        )
        print(json.dumps(plan, indent=2))
        return 0 if args.dry_run else 3

    api_key = os.environ.get("GOOGLE_FLOW_API_KEY")
    base_url = os.environ.get("GOOGLE_FLOW_BASE_URL")
    if not api_key or not base_url:
        print(
            "ERROR: GOOGLE_FLOW_API_KEY and GOOGLE_FLOW_BASE_URL are not set in the environment. "
            "Configure .env locally (never commit keys) or use still images with Remotion camera moves.",
            file=sys.stderr,
        )
        return 4

    # Placeholder request descriptor: Google Flow public API endpoints/schemas change frequently.
    # Keep keys in Authorization headers only, never log or write keys to disk.
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
    print(
        json.dumps(
            {
                **plan,
                "status": "endpoint-adapter-required",
                "message": (
                    "Spend confirmation received for one call, and env vars are configured. "
                    "Verify the current Google Flow REST/MCP endpoint schema in GOOGLE_FLOW_BASE_URL "
                    "or generate the clip inside Google Flow UI and drop the MP4 at --out."
                ),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
