#!/usr/bin/env python3
"""Download (where permitted) or read a local reference video, sample frames, and transcribe.

IMPORTANT:
- Respects site terms and rate limits. Never attempts to bypass logins, bot checks, or blocks.
- If a URL cannot be downloaded with yt-dlp, asks the user to upload the file directly.
- Learns technique ONLY (pacing, shot lengths, colour palette, camera habits, hook style,
  music mood, story structure). Never copy characters, dialogue, or scenes.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def is_url(value: str) -> bool:
    return value.startswith("http://") or value.startswith("https://")


def download_reference(url: str, out_dir: Path) -> Path | None:
    if not shutil.which("yt-dlp"):
        print(
            "NOTICE: yt-dlp is not installed. Install yt-dlp (only for permitted URLs) "
            "or ask the user to upload the reference video file directly.",
            file=sys.stderr,
        )
        return None

    target_template = str(out_dir / "reference.%(ext)s")
    cmd = [
        "yt-dlp",
        "--no-playlist",
        "-f",
        "mp4/bestvideo[ext=mp4]+bestaudio[ext=m4a]/best",
        "-o",
        target_template,
        url,
    ]
    print(f"Downloading reference (if permitted by site): {url}")
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(
            "COULD NOT DOWNLOAD REFERENCE (site may disallow downloads, rate-limit, or require login).\n"
            "Do NOT bypass blocks. Please ask the user to upload the video file directly.\n"
            f"yt-dlp stderr: {proc.stderr.strip()[:500]}",
            file=sys.stderr,
        )
        return None

    matches = sorted(out_dir.glob("reference.*"))
    return matches[0] if matches else None


def probe_video(video_path: Path) -> dict[str, Any]:
    if not shutil.which("ffprobe"):
        return {"warning": "ffprobe not installed; duration/resolution not measured."}
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(video_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        return {"warning": f"ffprobe failed: {proc.stderr.strip()[:300]}"}
    data = json.loads(proc.stdout)
    fmt = data.get("format", {})
    v_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    return {
        "durationSec": float(fmt.get("duration", 0.0)),
        "width": v_stream.get("width"),
        "height": v_stream.get("height"),
        "codec": v_stream.get("codec_name"),
        "rFrameRate": v_stream.get("r_frame_rate"),
    }


def sample_frames(video_path: Path, frames_dir: Path, every_sec: float) -> list[str]:
    if not shutil.which("ffmpeg"):
        print("WARNING: ffmpeg not installed; skipping frame sampling.", file=sys.stderr)
        return []
    frames_dir.mkdir(parents=True, exist_ok=True)
    pattern = str(frames_dir / "frame_%04d.jpg")
    fps_expr = f"1/{max(0.25, every_sec):.2f}"
    cmd = ["ffmpeg", "-y", "-i", str(video_path), "-vf", f"fps={fps_expr},scale='min(960,iw)':-2", "-q:v", "4", pattern]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(f"WARNING: frame sampling failed: {proc.stderr.strip()[:300]}", file=sys.stderr)
        return []
    return [str(p) for p in sorted(frames_dir.glob("frame_*.jpg"))]


def extract_audio(video_path: Path, audio_out: Path) -> bool:
    if not shutil.which("ffmpeg"):
        return False
    cmd = ["ffmpeg", "-y", "-i", str(video_path), "-vn", "-ac", "1", "-ar", "16000", str(audio_out)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode == 0 and audio_out.is_file()


def write_brief_template(
    brief_path: Path,
    source: str,
    probe: dict[str, Any],
    frames: list[str],
    transcript: dict[str, Any] | None,
) -> None:
    lines = [
        "# Reference Brief (Technique Only — Never Copy)",
        "",
        f"- **Source:** `{source}`",
        f"- **Measured Duration:** {probe.get('durationSec', 'unknown')} s",
        f"- **Measured Resolution:** {probe.get('width', '?')}x{probe.get('height', '?')}",
        f"- **Sampled Frames:** {len(frames)}",
        f"- **Transcript Status:** {transcript.get('timingSource', 'unavailable') if transcript else 'unavailable'}",
        "",
        "## Originality Rule",
        "Use this brief ONLY for technique: pacing, shot rhythm, hook type, camera habits,",
        "colour mood, music mood, and story structure. Never copy characters, dialogue, or scenes.",
        "",
        "## Craft Analysis (fill in using AI Studio / Gemini or visual frame inspection)",
        "- **First 3-second hook style:** TODO",
        "- **Average shot length & pacing curve:** TODO",
        "- **Dominant colour palette & lighting mood:** TODO",
        "- **Camera habits (push-in, pan, whip, static):** TODO",
        "- **Music & SFX energy shifts:** TODO",
        "- **Story structure beats:** TODO",
        "",
        "## Transcript Excerpt",
        "```text",
        (transcript.get("text", "") if transcript else "(No transcript extracted — upload audio or install faster-whisper.)"),
        "```",
        "",
        "## Sampled Frame Paths",
    ]
    for fp in frames[:24]:
        lines.append(f"- `{fp}`")
    if len(frames) > 24:
        lines.append(f"- ... ({len(frames) - 24} more frames)")

    brief_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyse a reference video link or local file.")
    parser.add_argument("--input", required=True, help="Reference video URL or local file path.")
    parser.add_argument("--out-dir", required=True, help="Directory to store frames, transcript, and brief.")
    parser.add_argument("--every-sec", type=float, default=1.5, help="Sample one frame every N seconds.")
    parser.add_argument("--language", default=None, help="Optional language hint for transcription (e.g. hi, en).")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    video_path: Path | None
    if is_url(args.input):
        video_path = download_reference(args.input, out_dir)
        if video_path is None:
            brief_path = out_dir / "reference-brief.md"
            brief_path.write_text(
                "# Reference Brief — Download Unavailable\n\n"
                f"Could not download `{args.input}` automatically.\n"
                "Please ask the user to upload the video file, screenshots, or caption/transcript.\n",
                encoding="utf-8",
            )
            return 3
    else:
        video_path = Path(args.input)
        if not video_path.is_file():
            print(f"ERROR: Local reference file not found: {video_path}", file=sys.stderr)
            return 2

    probe = probe_video(video_path)
    frames = sample_frames(video_path, out_dir / "frames", every_sec=args.every_sec)

    transcript: dict[str, Any] | None = None
    audio_wav = out_dir / "reference_audio.wav"
    if extract_audio(video_path, audio_wav):
        transcribe_script = Path(__file__).with_name("transcribe.py")
        tx_out = out_dir / "transcript.json"
        cmd = [sys.executable, str(transcribe_script), "--audio", str(audio_wav), "--out", str(tx_out)]
        if args.language:
            cmd += ["--language", args.language]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode == 0 and tx_out.is_file():
            transcript = json.loads(tx_out.read_text(encoding="utf-8"))

    brief_path = out_dir / "reference-brief.md"
    write_brief_template(brief_path, args.input, probe, frames, transcript)

    summary = {
        "video": str(video_path),
        "probe": probe,
        "framesSampled": len(frames),
        "briefPath": str(brief_path),
        "geminiKeyConfigured": bool(os.environ.get("GEMINI_API_KEY")),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
