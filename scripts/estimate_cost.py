#!/usr/bin/env python3
"""Estimate credit and cash cost before making any paid API or Google Flow call.

Follows AGENTS.md Rule 1 (Ask before spending) and Rule 2 (Free first).
Rates below are conservative planning estimates — always check current Google Flow,
Gemini API, and TTS pricing/quotas before approving spend.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

# Conservative default planning estimates (verify live platform rates before spending)
DEFAULT_RATES = {
    "nano_banana_image_free_daily": 0.0,
    "nano_banana_image_paid_credits": 2.0,
    "flow_omni_flash_credits_per_sec": 4.0,
    "flow_veo_lite_credits_per_sec": 8.0,
    "flow_daily_free_credits": 50.0,
    "tts_elevenlabs_credits_per_char": 1.0,
    "tts_local_free_credits": 0.0,
    "sfx_elevenlabs_credits_per_clip": 20.0,
    "sfx_local_free_credits": 0.0,
    "music_local_free_credits": 0.0,
    "music_paid_credits_per_track": 100.0,
}


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def estimate_project(project: dict[str, Any], daily_free_available: float) -> dict[str, Any]:
    shots = project.get("shots", [])
    characters = project.get("characters", [])
    voice_lines = project.get("voiceLines", [])
    sfx_cues = project.get("sfxCues", [])
    music_cues = project.get("musicCues", [])

    # Images (character sheets + keyframes/backgrounds)
    paid_image_count = 0
    free_image_count = 0
    for ch in characters:
        if ch.get("paidBatch", False):
            paid_image_count += 1
        else:
            free_image_count += 1

    still_shots = 0
    video_shots = 0
    flow_credits = 0.0
    video_breakdown: list[dict[str, Any]] = []

    for shot in shots:
        media_type = shot.get("mediaType", "still")
        if media_type == "video":
            video_shots += 1
            dur_sec = float(shot.get("durationSec", 4.0))
            model = str(shot.get("videoModel", "omni-flash-1.2")).lower()
            provider = str(shot.get("provider", "google-flow")).lower()

            if provider in {"local", "wan", "ltx", "free"}:
                cost = 0.0
            elif "veo" in model:
                cost = dur_sec * DEFAULT_RATES["flow_veo_lite_credits_per_sec"]
            else:
                cost = dur_sec * DEFAULT_RATES["flow_omni_flash_credits_per_sec"]

            flow_credits += cost
            video_breakdown.append(
                {
                    "id": shot.get("id", "unknown"),
                    "durationSec": dur_sec,
                    "provider": provider,
                    "model": model,
                    "estimatedFlowCredits": round(cost, 2),
                }
            )
        else:
            still_shots += 1
            if shot.get("paidImage", False):
                paid_image_count += 1
            else:
                free_image_count += 1

    image_credits = paid_image_count * DEFAULT_RATES["nano_banana_image_paid_credits"]

    # Voice / TTS
    tts_chars_paid = 0
    tts_lines_free = 0
    for line in voice_lines:
        provider = str(line.get("provider", "local")).lower()
        takes = int(line.get("takes", 2))
        text = str(line.get("text", ""))
        if provider in {"elevenlabs", "paid"}:
            tts_chars_paid += len(text) * takes
        else:
            tts_lines_free += takes

    tts_credits = tts_chars_paid * DEFAULT_RATES["tts_elevenlabs_credits_per_char"]

    # SFX & Music
    sfx_paid = sum(1 for s in sfx_cues if str(s.get("provider", "free")).lower() not in {"free", "local", "library"})
    sfx_free = len(sfx_cues) - sfx_paid
    sfx_credits = sfx_paid * DEFAULT_RATES["sfx_elevenlabs_credits_per_clip"]

    music_paid = sum(1 for m in music_cues if str(m.get("provider", "free")).lower() not in {"free", "local", "library"})
    music_free = len(music_cues) - music_paid
    music_credits = music_paid * DEFAULT_RATES["music_paid_credits_per_track"]

    daily_used = min(daily_free_available, flow_credits)
    flow_pool_needed = max(0.0, flow_credits - daily_free_available)

    total_paid_credits = round(flow_pool_needed + image_credits + tts_credits + sfx_credits + music_credits, 2)
    requires_approval = total_paid_credits > 0 or flow_credits > 0

    return {
        "title": project.get("title", "Untitled"),
        "targetDurationSec": project.get("lengthSec", 60),
        "aspect": project.get("aspect", "16:9"),
        "language": project.get("language", "Hindi"),
        "summary": {
            "characterSheets": len(characters),
            "stillShots": still_shots,
            "videoActionShots": video_shots,
            "freeImages": free_image_count,
            "paidImages": paid_image_count,
            "freeTtsTakes": tts_lines_free,
            "paidTtsChars": tts_chars_paid,
            "freeSfx": sfx_free,
            "paidSfx": sfx_paid,
            "freeMusic": music_free,
            "paidMusic": music_paid,
        },
        "credits": {
            "flowGrossCredits": round(flow_credits, 2),
            "flowDailyFreeApplied": round(daily_used, 2),
            "flowMonthlyPoolNeeded": round(flow_pool_needed, 2),
            "paidImageCredits": round(image_credits, 2),
            "paidTtsCredits": round(tts_credits, 2),
            "paidSfxCredits": round(sfx_credits, 2),
            "paidMusicCredits": round(music_credits, 2),
            "totalPaidCreditsBeyondDailyFree": total_paid_credits,
        },
        "videoShots": video_breakdown,
        "requiresUserApproval": requires_approval,
        "approvalRule": "One explicit yes from the user pays for ONE paid call only.",
        "note": "Estimates only. Verify live Google Flow, Gemini API, and TTS credit rates before spending.",
    }


def format_report(est: dict[str, Any]) -> str:
    s = est["summary"]
    c = est["credits"]
    lines = [
        "=== Anime Studio Cost Estimate ===",
        f"Project: {est['title']} ({est['targetDurationSec']}s, {est['aspect']}, {est['language']})",
        "",
        "Shots & Assets:",
        f"  - Still shots (Remotion camera moves, 0 Flow credits): {s['stillShots']}",
        f"  - AI video action shots: {s['videoActionShots']}",
        f"  - Images (free daily tier / paid): {s['freeImages']} free, {s['paidImages']} paid",
        f"  - Voice takes (free/local / paid chars): {s['freeTtsTakes']} free takes, {s['paidTtsChars']} paid chars",
        f"  - SFX (free library / paid): {s['freeSfx']} free, {s['paidSfx']} paid",
        f"  - Music (free library / paid): {s['freeMusic']} free, {s['paidMusic']} paid",
        "",
        "Estimated Credits:",
        f"  - Google Flow gross credits: {c['flowGrossCredits']}",
        f"  - Daily free Flow credits applied: -{c['flowDailyFreeApplied']}",
        f"  - Flow pool credits needed: {c['flowMonthlyPoolNeeded']}",
        f"  - Paid image credits: {c['paidImageCredits']}",
        f"  - Paid TTS credits (chars): {c['paidTtsCredits']}",
        f"  - Paid SFX credits: {c['paidSfxCredits']}",
        f"  - Paid Music credits: {c['paidMusicCredits']}",
        f"  => TOTAL PAID CREDITS BEYOND FREE DAILY CAP: {c['totalPaidCreditsBeyondDailyFree']}",
    ]
    if est["videoShots"]:
        lines.append("")
        lines.append("Action Video Shot Breakdown:")
        for v in est["videoShots"]:
            lines.append(
                f"  - {v['id']}: {v['durationSec']}s ({v['provider']} / {v['model']}) -> {v['estimatedFlowCredits']} credits"
            )
    lines.append("")
    if est["requiresUserApproval"]:
        lines.append("APPROVAL REQUIRED: Do NOT call paid endpoints until the user says YES.")
        lines.append(f"Rule: {est['approvalRule']}")
    else:
        lines.append("ZERO PAID CREDITS: Safe to proceed on free/local tools.")
    lines.append(f"Note: {est['note']}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Estimate credits before running paid Anime Studio calls.")
    parser.add_argument("--project", required=True, help="Path to project.json")
    parser.add_argument(
        "--daily-free",
        type=float,
        default=DEFAULT_RATES["flow_daily_free_credits"],
        help="Available daily free Google Flow credits (default: 50).",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON report instead of text.")
    parser.add_argument(
        "--require-zero",
        action="store_true",
        help="Exit non-zero if any paid credits beyond daily free are estimated.",
    )
    args = parser.parse_args()

    project_path = Path(args.project)
    if not project_path.is_file():
        print(f"ERROR: project file not found: {project_path}", file=sys.stderr)
        return 2

    project = load_json(project_path)
    est = estimate_project(project, daily_free_available=args.daily_free)

    if args.json:
        print(json.dumps(est, ensure_ascii=False, indent=2))
    else:
        print(format_report(est))

    if args.require_zero and est["credits"]["totalPaidCreditsBeyondDailyFree"] > 0:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
