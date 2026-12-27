#!/usr/bin/env python3
"""Mix voice, music, ambience, and sound effects with voice always on top.

Rule from blueprint: music and effects sit 12 to 18 dB under the voice.
Uses ffmpeg with optional sidechain ducking and loudness normalization (-14 LUFS).
Supports --dry-run to print the exact ffmpeg command even if ffmpeg is not installed.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_ffmpeg_command(
    out_path: Path,
    voice: Path | None,
    music: Path | None,
    sfx: Path | None,
    ambience: Path | None,
    music_db: float,
    sfx_db: float,
    ambience_db: float,
    target_lufs: float,
    duck: bool,
) -> list[str]:
    if not any([voice, music, sfx, ambience]):
        raise ValueError("At least one input track (--voice, --music, --sfx, or --ambience) is required.")

    inputs: list[str] = []
    filters: list[str] = []
    idx = 0
    voice_label = None
    bed_labels: list[str] = []

    if voice:
        inputs += ["-i", str(voice)]
        filters.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0dB[v_in]")
        voice_label = "v_in"
        idx += 1

    if music:
        inputs += ["-i", str(music)]
        filters.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={music_db:.1f}dB[m_in]")
        bed_labels.append("m_in")
        idx += 1

    if ambience:
        inputs += ["-i", str(ambience)]
        filters.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={ambience_db:.1f}dB[a_in]")
        bed_labels.append("a_in")
        idx += 1

    if sfx:
        inputs += ["-i", str(sfx)]
        filters.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={sfx_db:.1f}dB[s_in]")
        bed_labels.append("s_in")
        idx += 1

    if voice_label and bed_labels:
        # Combine non-voice bed tracks
        if len(bed_labels) == 1:
            bed_raw = bed_labels[0]
        else:
            joined = "".join(f"[{lbl}]" for lbl in bed_labels)
            filters.append(f"{joined}amix=inputs={len(bed_labels)}:normalize=0:dropout_transition=0[bed_raw]")
            bed_raw = "bed_raw"

        if duck:
            # Split voice so one copy drives sidechain compression on the music/SFX bed
            filters.append(f"[{voice_label}]asplit=2[v_main][v_sc]")
            filters.append(
                f"[{bed_raw}][v_sc]sidechaincompress=threshold=0.04:ratio=6:attack=15:release=260[bed_duck]"
            )
            filters.append(
                f"[v_main][bed_duck]amix=inputs=2:duration=longest:normalize=0:dropout_transition=0,"
                f"loudnorm=I={target_lufs:.1f}:TP=-1.0:LRA=11[out]"
            )
        else:
            filters.append(
                f"[{voice_label}][{bed_raw}]amix=inputs=2:duration=longest:normalize=0:dropout_transition=0,"
                f"loudnorm=I={target_lufs:.1f}:TP=-1.0:LRA=11[out]"
            )
    else:
        only_labels = ([voice_label] if voice_label else []) + bed_labels
        if len(only_labels) == 1:
            filters.append(f"[{only_labels[0]}]loudnorm=I={target_lufs:.1f}:TP=-1.0:LRA=11[out]")
        else:
            joined = "".join(f"[{lbl}]" for lbl in only_labels)
            filters.append(
                f"{joined}amix=inputs={len(only_labels)}:duration=longest:normalize=0:dropout_transition=0,"
                f"loudnorm=I={target_lufs:.1f}:TP=-1.0:LRA=11[out]"
            )

    filter_complex = ";".join(filters)
    cmd = ["ffmpeg", "-y", *inputs, "-filter_complex", filter_complex, "-map", "[out]", "-ar", "48000", "-ac", "2"]
    if out_path.suffix.lower() in {".mp3", ".m4a", ".aac"}:
        cmd += ["-b:a", "192k"]
    cmd.append(str(out_path))
    return cmd


def main() -> int:
    parser = argparse.ArgumentParser(description="Mix voice, music, ambience, and SFX with voice always on top.")
    parser.add_argument("--voice", type=Path, help="Voice/dialogue track.")
    parser.add_argument("--music", type=Path, help="Background music track.")
    parser.add_argument("--sfx", type=Path, help="Sound effects stem.")
    parser.add_argument("--ambience", type=Path, help="Scene ambience stem.")
    parser.add_argument("--out", type=Path, required=True, help="Output mixed audio file (wav/mp3/m4a).")
    parser.add_argument("--music-db", type=float, default=-15.0, help="Music gain in dB (blueprint: -12 to -18).")
    parser.add_argument("--sfx-db", type=float, default=-12.0, help="SFX gain in dB (blueprint: -12 to -18).")
    parser.add_argument("--ambience-db", type=float, default=-16.0, help="Ambience gain in dB (blueprint: -12 to -18).")
    parser.add_argument("--lufs", type=float, default=-14.0, help="Target integrated loudness (LUFS).")
    parser.add_argument("--no-duck", action="store_true", help="Disable sidechain ducking under dialogue.")
    parser.add_argument("--dry-run", action="store_true", help="Print ffmpeg command without executing.")
    args = parser.parse_args()

    # Warn if caller pushes music/SFX louder than the blueprint's -12..-18 dB rule
    for name, val in [("music-db", args.music_db), ("sfx-db", args.sfx_db), ("ambience-db", args.ambience_db)]:
        if val > -12.0 or val < -18.0:
            print(f"WARNING: --{name} {val} dB is outside the recommended -12 to -18 dB band under voice.", file=sys.stderr)

    for label, p in [("voice", args.voice), ("music", args.music), ("sfx", args.sfx), ("ambience", args.ambience)]:
        if p is not None and not p.is_file() and not args.dry_run:
            print(f"ERROR: {label} file not found: {p}", file=sys.stderr)
            return 2

    cmd = build_ffmpeg_command(
        out_path=args.out,
        voice=args.voice,
        music=args.music,
        sfx=args.sfx,
        ambience=args.ambience,
        music_db=args.music_db,
        sfx_db=args.sfx_db,
        ambience_db=args.ambience_db,
        target_lufs=args.lufs,
        duck=not args.no_duck,
    )

    if args.dry_run:
        print("DRY RUN — ffmpeg command:")
        print(" ".join(cmd))
        return 0

    if not shutil.which("ffmpeg"):
        print("ERROR: ffmpeg is not installed. Install ffmpeg or re-run with --dry-run.", file=sys.stderr)
        return 3

    args.out.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(cmd)
    if proc.returncode != 0:
        return proc.returncode

    print(f"Mixed audio written to {args.out}")
    print("HONEST NOTE: Automated mix applies target gain/LUFS, but cannot hear balance or emotion. Please listen once.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
