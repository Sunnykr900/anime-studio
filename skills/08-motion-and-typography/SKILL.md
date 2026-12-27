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
   - `shots`: every shot's `startFrame`, `durationInFrames`, `mediaType`, `cameraMove`, optional `layers` (parallax), `transitionIn`, `speedLines`, `shake`, `flash`, `atmosphere`.
   - `subtitles`: populated directly from `scripts/transcribe.py` word timestamps.
   - `kineticTexts`: stylized shout/impact words synced to SFX hits.
   - `audio`: points to `audio/master_mix.wav` produced by `scripts/mix.py`.
3. Type-check and bundle:
   ```bash
   cd remotion-template && npm run typecheck && npm run build
   ```
4. Render a **low-resolution draft** first (`--scale=0.5`) before any full-res final render.
