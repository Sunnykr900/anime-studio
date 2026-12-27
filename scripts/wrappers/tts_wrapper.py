#!/usr/bin/env python3
"""Safe wrapper for Text-to-Speech (ElevenLabs first choice; open-source Hindi TTS fallback).

Supports generating two takes per dialogue line so transcribe.py can pick the cleaner take.
Reads API keys strictly from environment variables.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path


def mcp_info() -> int:
    info = {
        "server": "tts",
        "role": "Dialogue & narration TTS (ElevenLabs or free open-source Hindi-capable TTS).",
        "envPresent": {
            "ELEVENLABS_API_KEY": bool(os.environ.get("ELEVENLABS_API_KEY")),
            "ELEVENLABS_DEFAULT_VOICE_ID": bool(os.environ.get("ELEVENLABS_DEFAULT_VOICE_ID")),
            "LOCAL_TTS_ENGINE": bool(os.environ.get("LOCAL_TTS_ENGINE")),
        },
        "policy": "free-tier-first",
        "languages": ["hi", "hinglish", "en"],
    }
    print(json.dumps(info, indent=2))
    return 0


def synth_edge_tts(text: str, voice: str, out_path: Path) -> None:
    import edge_tts  # type: ignore

    async def _run() -> None:
        communicate = edge_tts.Communicate(text=text, voice=voice)
        await communicate.save(str(out_path))

    asyncio.run(_run())


def synth_elevenlabs(text: str, voice_id: str, out_path: Path) -> None:
    import requests  # type: ignore

    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is not set.")
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    resp = requests.post(
        url,
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        },
        json={
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.75},
        },
        timeout=60,
    )
    resp.raise_for_status()
    out_path.write_bytes(resp.content)


def main() -> int:
    parser = argparse.ArgumentParser(description="TTS wrapper (2-take workflow, Hindi/Hinglish/English).")
    parser.add_argument("--mcp-info", action="store_true", help="Print server metadata.")
    parser.add_argument("--text", help="Spoken line.")
    parser.add_argument("--voice-id", help="Voice ID from voices.json.")
    parser.add_argument("--provider", default="local", choices=["local", "edge-tts", "elevenlabs"])
    parser.add_argument("--takes", type=int, default=2, help="Number of takes per line (blueprint: 2).")
    parser.add_argument("--out-dir", help="Output directory for take files.")
    parser.add_argument("--prefix", default="line", help="Filename prefix for takes.")
    parser.add_argument("--confirm-spend", action="store_true", help="Required for paid ElevenLabs calls.")
    parser.add_argument("--dry-run", action="store_true", help="Preview plan without generating audio.")
    args = parser.parse_args()

    if args.mcp_info:
        return mcp_info()

    if not args.text or not args.out_dir:
        print("ERROR: --text and --out-dir are required.", file=sys.stderr)
        return 2

    total_chars = len(args.text) * args.takes
    plan = {
        "provider": args.provider,
        "voiceId": args.voice_id or os.environ.get("ELEVENLABS_DEFAULT_VOICE_ID") or "hi-IN-MadhurNeural",
        "takes": args.takes,
        "charsTotal": total_chars,
        "outDir": args.out_dir,
        "prefix": args.prefix,
    }

    if args.dry_run:
        plan["status"] = "dry-run"
        print(json.dumps(plan, indent=2))
        return 0

    if args.provider == "elevenlabs" and not args.confirm_spend:
        print(
            f"BLOCKED: ElevenLabs call uses ~{total_chars} character credits. "
            "Ask user for YES first, then re-run with --confirm-spend.",
            file=sys.stderr,
        )
        return 3

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    voice_id = str(plan["voiceId"])
    created: list[str] = []

    try:
        for i in range(1, args.takes + 1):
            out_file = out_dir / f"{args.prefix}_take{i}.mp3"
            if args.provider == "elevenlabs":
                synth_elevenlabs(args.text, voice_id, out_file)
            else:
                synth_edge_tts(args.text, voice_id, out_file)
            created.append(str(out_file))
    except ImportError as exc:
        print(
            f"ERROR: Missing optional dependency ({exc}). "
            "Install edge-tts (pip install edge-tts) for free Hindi TTS or configure another open-source engine.",
            file=sys.stderr,
        )
        return 4
    except Exception as exc:
        print(f"ERROR: TTS generation failed: {exc}", file=sys.stderr)
        return 5

    print(json.dumps({"status": "ok", "files": created, "nextStep": "Run scripts/transcribe.py on both takes."}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
