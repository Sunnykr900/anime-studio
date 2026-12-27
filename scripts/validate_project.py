#!/usr/bin/env python3
"""DevOps / QA validator for Anime Studio projects and Remotion cue sheets.

Checks:
1. Valid JSON structure & required keys for project.json and cues.json.
2. Flexible user-decided duration (accepts ANY positive length — never forces 20s/60s!).
3. Shot timeline continuity (no accidental black gaps or overlaps).
4. Camera-angle metadata & variety check (warns on 3+ consecutive identical angles).
5. Focal-point bounds (0..100%) and subtitle frame bounds.
6. Referenced asset existence (when --assets-root is supplied).
7. Secret hygiene scan (never allows likely API keys/tokens in project files).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

VALID_CAMERA_ANGLES = {
    "eye-level",
    "low-angle",
    "high-angle",
    "worms-eye",
    "birds-eye",
    "dutch-tilt",
    "over-the-shoulder",
    "pov",
    "extreme-close-up",
    "two-shot",
    "tracking-side",
    "silhouette-backlight",
}

VALID_CAMERA_MOVES = {
    "static",
    "push-in",
    "pull-out",
    "punch-in",
    "zoom-to-focal",
    "pan-left",
    "pan-right",
    "pan-up",
    "pan-down",
    "crane-up",
    "crane-down",
    "whip-pan-left",
    "whip-pan-right",
    "dutch-push",
    "drift",
}

SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z\-_]{35}"),
    re.compile(r"sk-[0-9A-Za-z]{20,}"),
    re.compile(r"ghp_[0-9A-Za-z]{36}"),
    re.compile(r"github_pat_[0-9A-Za-z_]{20,}"),
    re.compile(r"xi-api-key[\"']?\s*[:=]\s*[\"'][0-9a-zA-Z]{20,}"),
]


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def check_angle_variety(shots: list[dict[str, Any]], warnings: list[str], errors: list[str]) -> None:
    streak_angle = None
    streak_len = 0
    for shot in shots:
        sid = shot.get("id", "unknown")
        angle = shot.get("cameraAngle")
        if angle is None:
            warnings.append(f"Shot '{sid}' has no cameraAngle set (recommended: see references/camera-angles.md).")
            streak_angle = None
            streak_len = 0
            continue
        if angle not in VALID_CAMERA_ANGLES:
            errors.append(f"Shot '{sid}' has unknown cameraAngle '{angle}'.")
        if angle == streak_angle:
            streak_len += 1
            if streak_len >= 3:
                warnings.append(
                    f"Camera angle variety warning: '{angle}' repeated {streak_len} shots in a row (at '{sid}')."
                )
        else:
            streak_angle = angle
            streak_len = 1


def validate_project(project: dict[str, Any], errors: list[str], warnings: list[str]) -> None:
    for key in ("title", "aspect", "language", "shots"):
        if key not in project:
            errors.append(f"project.json missing required key '{key}'.")

    length_sec = project.get("lengthSec")
    if length_sec is not None:
        if not isinstance(length_sec, (int, float)) or length_sec <= 0:
            errors.append(f"project.json lengthSec must be a positive number (got {length_sec!r}).")

    shots = project.get("shots", [])
    if not isinstance(shots, list) or not shots:
        errors.append("project.json must contain at least one shot.")
        return

    for shot in shots:
        sid = shot.get("id", "unknown")
        dur = shot.get("durationSec")
        if not isinstance(dur, (int, float)) or dur <= 0:
            errors.append(f"project.json shot '{sid}' durationSec must be > 0 (got {dur!r}).")
        move = shot.get("cameraMove")
        if move and move not in VALID_CAMERA_MOVES:
            errors.append(f"project.json shot '{sid}' has unknown cameraMove '{move}'.")

    check_angle_variety(shots, warnings, errors)


def validate_cues(
    cues: dict[str, Any],
    assets_root: Path | None,
    errors: list[str],
    warnings: list[str],
) -> None:
    meta = cues.get("meta")
    if not isinstance(meta, dict):
        errors.append("cues.json missing 'meta' object.")
        return

    fps = meta.get("fps")
    total_frames = meta.get("durationInFrames")
    if not isinstance(fps, int) or fps <= 0:
        errors.append(f"cues.json meta.fps must be a positive integer (got {fps!r}).")
    if not isinstance(total_frames, int) or total_frames <= 0:
        errors.append(f"cues.json meta.durationInFrames must be a positive integer (got {total_frames!r}).")

    shots = cues.get("shots", [])
    if not isinstance(shots, list) or not shots:
        errors.append("cues.json must contain at least one shot.")
        return

    cursor = 0
    for shot in shots:
        sid = shot.get("id", "unknown")
        start = shot.get("startFrame")
        dur = shot.get("durationInFrames")
        if not isinstance(start, int) or not isinstance(dur, int) or dur <= 0:
            errors.append(f"cues.json shot '{sid}' invalid startFrame/durationInFrames.")
            continue
        if start != cursor:
            errors.append(
                f"cues.json timeline gap/overlap at shot '{sid}': expected startFrame {cursor}, got {start}."
            )
        cursor = start + dur

        move = shot.get("cameraMove")
        if move not in VALID_CAMERA_MOVES:
            errors.append(f"cues.json shot '{sid}' has unknown cameraMove '{move}'.")

        fp = shot.get("focalPoint")
        if fp is not None:
            fx, fy = fp.get("x"), fp.get("y")
            if not (isinstance(fx, (int, float)) and 0 <= fx <= 100 and isinstance(fy, (int, float)) and 0 <= fy <= 100):
                errors.append(f"cues.json shot '{sid}' focalPoint must have x,y in 0..100.")

        if assets_root is not None:
            src = shot.get("src", "")
            if src and not (assets_root / src).is_file():
                errors.append(f"Missing asset for shot '{sid}': {assets_root / src}")
            for layer in shot.get("layers", []):
                lsrc = layer.get("src", "")
                if lsrc and not (assets_root / lsrc).is_file():
                    errors.append(f"Missing parallax layer asset for shot '{sid}': {assets_root / lsrc}")

    if isinstance(total_frames, int) and cursor != total_frames:
        errors.append(f"cues.json shots end at frame {cursor}, but meta.durationInFrames is {total_frames}.")

    check_angle_variety(shots, warnings, errors)

    for sub in cues.get("subtitles", []):
        sub_id = sub.get("id", "unknown")
        s, e = sub.get("startFrame", -1), sub.get("endFrame", -1)
        if not (isinstance(s, int) and isinstance(e, int) and 0 <= s < e <= total_frames):
            errors.append(f"Subtitle '{sub_id}' frame bounds [{s}, {e}] exceed [0, {total_frames}].")
        for w in sub.get("words", []):
            ws, we = w.get("startFrame", -1), w.get("endFrame", -1)
            if not (isinstance(ws, int) and isinstance(we, int) and s <= ws <= we <= e):
                errors.append(
                    f"Word '{w.get('word', '')}' in subtitle '{sub_id}' bounds [{ws}, {we}] outside [{s}, {e}]."
                )

    for kin in cues.get("kineticTexts", []):
        kid = kin.get("id", "unknown")
        ks, kd = kin.get("startFrame", -1), kin.get("durationInFrames", 0)
        if not (isinstance(ks, int) and isinstance(kd, int) and ks >= 0 and kd > 0 and ks + kd <= total_frames):
            errors.append(f"KineticText '{kid}' bounds [{ks}, {ks + kd}] exceed [0, {total_frames}].")


def scan_secrets(repo_root: Path, errors: list[str]) -> None:
    skip_dirs = {".git", "node_modules", "build", "out", "__pycache__", ".venv", "output"}
    text_exts = {".md", ".json", ".py", ".sh", ".ts", ".tsx", ".yml", ".yaml", ".example", ".txt"}
    for path in repo_root.rglob("*"):
        if any(part in skip_dirs for part in path.parts):
            continue
        if not path.is_file() or path.suffix.lower() not in text_exts:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except Exception:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(content):
                errors.append(f"Potential secret detected in {path.relative_to(repo_root)} (pattern {pat.pattern}).")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Anime Studio project, cues, cinematography, and hygiene.")
    parser.add_argument("--project", type=Path, help="Path to project.json")
    parser.add_argument("--cues", type=Path, help="Path to cues.json")
    parser.add_argument("--assets-root", type=Path, help="Root folder for cue src paths (e.g. remotion-template/public)")
    parser.add_argument("--scan-secrets", type=Path, help="Scan repo directory for accidental API keys/tokens.")
    parser.add_argument("--strict-warnings", action="store_true", help="Exit non-zero if any warnings are emitted.")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    if args.project:
        if not args.project.is_file():
            errors.append(f"project.json not found: {args.project}")
        else:
            validate_project(load_json(args.project), errors, warnings)

    if args.cues:
        if not args.cues.is_file():
            errors.append(f"cues.json not found: {args.cues}")
        else:
            validate_cues(load_json(args.cues), args.assets_root, errors, warnings)

    if args.scan_secrets:
        scan_secrets(args.scan_secrets, errors)

    result = {
        "ok": len(errors) == 0 and (not args.strict_warnings or len(warnings) == 0),
        "errors": errors,
        "warnings": warnings,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if errors:
        return 1
    if args.strict_warnings and warnings:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
