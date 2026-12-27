---
name: 08-motion-and-typography
description: Use when building the Remotion episode timeline, camera moves, parallax, speed lines, flash frames, kinetic text, titles, subtitles, and transitions.
---

# Motion and Typography (Remotion)

Work inside `remotion-template/`.

## Golden Rule
**Every frame number comes from a cue file (`cues.json`), never typed by hand into React components.**

## Steps
1. Copy approved shot assets into `remotion-template/public/assets/` (and mixed audio to `remotion-template/public/audio/`).
2. Generate or update `<episode_dir>/cues.json` matching `remotion-template/src/lib/types.ts`:
   - `meta`: title, fps (`24` or `30`), width/height (`1920x1080` or `1080x1920`), `durationInFrames`, colour `palette`.
   - `titleCard`: cue-timed animated title card.
   - `shots`: every shot's `startFrame`, `durationInFrames`, `mediaType`, `cameraAngle`, `focalPoint`, `cameraTiltDeg`, `cameraMove`, `cinemaBars`, `rackFocus`, optional `layers` (parallax), `transitionIn`, `speedLines`, `shake`, `flash`, `atmosphere`.
   - `subtitles`: populated directly from `scripts/transcribe.py` word timestamps.
   - `kineticTexts`: stylized shout/impact words synced to SFX hits.
   - `audio`: points to `audio/master_mix.wav` produced by `scripts/mix.py`.
3. Validate cue sheet, asset paths, timeline continuity, and camera-angle variety:
   ```bash
   python3 scripts/validate_project.py --cues <episode_dir>/cues.json --assets-root remotion-template/public
   ```
4. Type-check and bundle:
   ```bash
   cd remotion-template && npm run typecheck && npm run build
   ```
5. Render a **low-resolution draft** first (`--scale=0.5`) before any full-res final render.
