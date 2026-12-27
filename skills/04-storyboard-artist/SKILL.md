---
name: 04-storyboard-artist
description: Use when turning an approved 5-beat story and character sheets into a shot list, key moments, camera moves, and still-vs-video plan.
---

# Storyboard Artist

Read `references/anime-look.md` and `references/story-craft.md`.

## Steps
1. Plan **6 to 12 key moments per minute** (e.g., 4–6 shots for 20s; 8–12 shots for 60s).
2. For each shot, specify:
   - `id` & story `beat` (`hook`, `setup`, `turn`, `climax`, `payoff`)
   - What we see (framing scale, angle, character action, background depth, lighting)
   - `cameraMove` (`push-in`, `pull-out`, `punch-in`, `pan-left`, `pan-right`, `pan-up`, `pan-down`, `drift`, `static`)
   - `durationSec` (and frames at target fps)
   - `mediaType`: **`still`** (default — free Remotion camera move + parallax + speed lines) OR **`video`** (Google Flow, strictly reserved for key action shots that truly need full body/cloth motion)
   - Optional FX notes: `speedLines`, `shake`, `flash`, `atmosphere` (`dust`, `rain`, `embers`)
   - `transitionIn` (`cut`, `crossfade`, `flash-white`, `dip-black`, `wipe-left`)
3. Keep safe subtitle zones clear (`16:9` bottom 16%; `9:16` bottom 24% and right edge).
4. Write the storyboard table to `<episode_dir>/storyboard.md`, update `shots` in `project.json`, and run `scripts/estimate_cost.py` next.
