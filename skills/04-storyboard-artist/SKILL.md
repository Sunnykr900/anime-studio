---
name: 04-storyboard-artist
description: Use when turning an approved story into a cinematography-first shot list with camera angles, focal points, lens depth, and still-vs-video planning for any user-chosen runtime.
---

# Storyboard Artist (Camera-Angle First)

Read `references/camera-angles.md`, `references/anime-look.md`, and `references/story-craft.md`.

## Steps
1. **Scale to the user's exact runtime** (do NOT force a fixed shot count or duration cap). Typical density is ~6 to 12 key moments per minute (`lengthSec ÷ 5` to `lengthSec ÷ 10`). For multi-minute episodes, group shots into scenes/chapters.
2. For **every shot**, design the cinematography explicitly:
   - `id` & story `beat` (`hook`, `setup`, `turn`, `climax`, `payoff`)
   - `cameraAngle`: choose deliberately from `references/camera-angles.md` (`eye-level`, `low-angle`, `high-angle`, `worms-eye`, `birds-eye`, `dutch-tilt`, `over-the-shoulder`, `pov`, `extreme-close-up`, `two-shot`, `tracking-side`, `silhouette-backlight`)
   - `focalPoint`: `{ "x": 0..100, "y": 0..100 }` anchor for Remotion zooms/pushes (eyes, glowing prop, horizon vanishing point)
   - `cameraTiltDeg`: optional Dutch tilt degrees (e.g. `-5` or `6`)
   - `cameraMove`: `static`, `push-in`, `pull-out`, `punch-in`, `zoom-to-focal`, `pan-left`, `pan-right`, `pan-up`, `pan-down`, `crane-up`, `crane-down`, `whip-pan-left`, `whip-pan-right`, `dutch-push`, or `drift`
   - `cinemaBars` / `rackFocus`: enable sparingly for dramatic reveals, twists, or action peaks
   - `durationSec` (and frames at target fps)
   - `mediaType`: **`still`** (default — free Remotion camera rig) OR **`video`** (Google Flow, strictly reserved for key action shots that truly need full articulation)
   - Optional FX notes: `speedLines`, `shake`, `flash`, `atmosphere` (`dust`, `rain`, `embers`), `transitionIn`
3. **Angle Variety & 180° Rule Check:**
   - Never stack **3 consecutive shots** with the same `cameraAngle`.
   - Maintain screen direction across action cuts unless reversing intentionally via cutaway or whip-pan.
4. Keep safe subtitle zones clear (`16:9` bottom 16%; `9:16` bottom 24% and right edge).
5. Write the storyboard table to `<episode_dir>/storyboard.md`, update `shots` in `project.json`, run `scripts/validate_project.py` to check angle variety, and run `scripts/estimate_cost.py` next.
