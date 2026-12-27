---
name: 05-visual-generator
description: Use when generating anime keyframes, backgrounds, and approved action video clips via Nano Banana 3 and Google Flow.
---

# Visual Generator

Read `AGENTS.md` Rules 1, 2, 3, 5, and 8 before generating anything.

## Hard Spend & Draft Rules
- **Drafts before finals:** generate at low resolution first; full resolution only after user approval.
- **Free first:** use Nano Banana 3 free daily quota for keyframes/backgrounds; use Google Flow **only** for shots marked `mediaType: "video"`.
- **Ask before spending:** before any paid video clip or paid image batch, run `scripts/estimate_cost.py`, state the credit cost, and wait for a clear **yes**. **One yes pays for one call.**
- **Redo rules:**
  - Weak still picture → inspect, fix the prompt, redo **once**.
  - Weak paid video clip → **never** repeat without a **new explicit yes** from the user.

## Steps
1. For every `still` shot, build the prompt by combining:
   - Exact **fixed word description** of every character present (from `03-character-designer`)
   - **Camera angle & lens perspective** from `references/camera-angles.md` (angle name, wide/standard/telephoto lens feel, foreground/midground/background depth, and room around `focalPoint`)
   - Storyboard pose, expression, and screen direction continuity (180° rule)
   - Lighting direction, locked scene colour palette, hand-drawn TV-anime linework & cel-shading craft notes (`references/anime-look.md`)
   - Negative hygiene: `no text, no watermark, no speech bubbles, no extra fingers`
   - Zero references to existing anime, studios, artists, or real people.
2. Call Nano Banana 3 (or `scripts/wrappers/nano_banana_wrapper.py`). Save to `<episode_dir>/assets/`.
3. **Inspect every generated image visually** (Rule 5). Flag anything weak honestly using `references/checks.md`.
4. For any `video` shot **after** user says YES to that single call:
   - Call Google Flow (`scripts/wrappers/flow_wrapper.py --confirm-spend` or active MCP tool) starting from its approved keyframe.
   - Generate a frame sheet with `scripts/frame_sheet.sh` and inspect start/middle/end frames for consistency.
5. Update asset paths and status inside `project.json`.
