#!/usr/bin/env python3
"""Generate word-level timestamps from audio (and optionally convert to Remotion frame cues).

Priority order (free-first):
1. Local faster-whisper (if installed)
2. Local openai-whisper (if installed)
3. Honest fallback: proportional word-timing estimate from --text and audio duration
   (clearly labeled timingSource="estimated" so agents never pretend it was measured).
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import wave
from pathlib import Path
from typing import Any


def get_audio_duration_sec(audio_path: Path) -> float | None:
    if shutil.which("ffprobe"):
        cmd = [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(audio_path),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode == 0:
            try:
                return float(proc.stdout.strip())
            except ValueError:
                pass
    if audio_path.suffix.lower() == ".wav":
        try:
            with wave.open(str(audio_path), "rb") as wf:
                frames = wf.getnframes()
                rate = wf.getframerate()
                if rate > 0:
                    return frames / float(rate)
        except Exception:
            pass
    return None


def try_faster_whisper(audio_path: Path, model_name: str, language: str | None) -> dict[str, Any] | None:
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        return None

    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(audio_path), language=language, word_timestamps=True)
    words: list[dict[str, Any]] = []
    full_text_parts: list[str] = []
    for seg in segments:
        full_text_parts.append(seg.text.strip())
        for w in seg.words or []:
            words.append(
                {
                    "word": w.word.strip(),
                    "startSec": round(float(w.start), 3),
                    "endSec": round(float(w.end), 3),
                }
            )
    return {
        "timingSource": "measured-faster-whisper",
        "model": model_name,
        "language": getattr(info, "language", language or "auto"),
        "text": " ".join(p for p in full_text_parts if p),
        "words": words,
    }


def try_openai_whisper(audio_path: Path, model_name: str, language: str | None) -> dict[str, Any] | None:
    try:
        import whisper  # type: ignore
    except ImportError:
        return None

    model = whisper.load_model(model_name)
    result = model.transcribe(str(audio_path), language=language, word_timestamps=True)
    words: list[dict[str, Any]] = []
    for seg in result.get("segments", []):
        for w in seg.get("words", []):
            words.append(
                {
                    "word": str(w.get("word", "")).strip(),
                    "startSec": round(float(w.get("start", 0.0)), 3),
                    "endSec": round(float(w.get("end", 0.0)), 3),
                }
            )
    return {
        "timingSource": "measured-openai-whisper",
        "model": model_name,
        "language": result.get("language", language or "auto"),
        "text": str(result.get("text", "")).strip(),
        "words": words,
    }


def proportional_estimate(text: str, duration_sec: float, language: str | None) -> dict[str, Any]:
    tokens = [t for t in text.strip().split() if t]
    if not tokens:
        return {
            "timingSource": "estimated-empty",
            "language": language or "unknown",
            "text": "",
            "durationSec": round(duration_sec, 3),
            "words": [],
        }

    # Weight slightly by character count so longer words receive slightly more time
    weights = [max(1, len(tok)) for tok in tokens]
    total_w = float(sum(weights))
    usable = max(0.2, duration_sec)
    cursor = 0.0
    words: list[dict[str, Any]] = []
    for tok, w in zip(tokens, weights):
        span = usable * (w / total_w)
        start = cursor
        end = cursor + span
        words.append(
            {
                "word": tok,
                "startSec": round(start, 3),
                "endSec": round(end, 3),
            }
        )
        cursor = end

    return {
        "timingSource": "estimated-proportional-fallback",
        "warning": "No local Whisper model installed. Verify actual word sync by listening once.",
        "language": language or "unknown",
        "text": text.strip(),
        "durationSec": round(duration_sec, 3),
        "words": words,
    }


def attach_frames(result: dict[str, Any], fps: int, start_offset_sec: float) -> dict[str, Any]:
    for w in result.get("words", []):
        w["startFrame"] = int(round((float(w["startSec"]) + start_offset_sec) * fps))
        w["endFrame"] = max(w["startFrame"] + 1, int(round((float(w["endSec"]) + start_offset_sec) * fps)))
    result["fps"] = fps
    result["startOffsetSec"] = start_offset_sec
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract word timestamps from audio.")
    parser.add_argument("--audio", help="Path to input audio file (wav/mp3/m4a).")
    parser.add_argument("--text", help="Optional fallback script text if Whisper is unavailable.")
    parser.add_argument("--duration", type=float, help="Fallback duration in seconds if audio is omitted.")
    parser.add_argument("--model", default="base", help="Whisper model size (default: base).")
    parser.add_argument("--language", default=None, help="Language code e.g. hi, en (optional).")
    parser.add_argument("--fps", type=int, default=24, help="FPS for Remotion frame numbers (default: 24).")
    parser.add_argument("--offset", type=float, default=0.0, help="Timeline start offset in seconds.")
    parser.add_argument("--out", help="Output JSON path (prints to stdout if omitted).")
    args = parser.parse_args()

    result: dict[str, Any] | None = None

    if args.audio:
        audio_path = Path(args.audio)
        if not audio_path.is_file():
            print(f"ERROR: audio file not found: {audio_path}", file=sys.stderr)
            return 2
        result = try_faster_whisper(audio_path, args.model, args.language)
        if result is None:
            result = try_openai_whisper(audio_path, args.model, args.language)
        if result is None and args.text:
            dur = args.duration or get_audio_duration_sec(audio_path)
            if dur is None:
                print("ERROR: Could not measure audio duration; install ffprobe or pass --duration.", file=sys.stderr)
                return 3
            result = proportional_estimate(args.text, dur, args.language)
        elif result is None:
            print(
                "ERROR: Neither faster-whisper nor openai-whisper is installed. "
                "Install one (pip install faster-whisper) or pass --text for an estimated fallback.",
                file=sys.stderr,
            )
            return 4
    elif args.text and args.duration:
        result = proportional_estimate(args.text, args.duration, args.language)
    else:
        print("ERROR: Provide --audio, or both --text and --duration for estimated cues.", file=sys.stderr)
        return 2

    result = attach_frames(result, fps=args.fps, start_offset_sec=args.offset)
    payload = json.dumps(result, ensure_ascii=False, indent=2)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload + "\n", encoding="utf-8")
        print(f"Wrote word timestamps ({result['timingSource']}) to {out_path}")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
