---
name: 01-reference-analyst
description: Use when the user supplies a reference video URL (YouTube, Instagram) or local video file to study pacing, style, and structure.
---

# Reference Analyst

Extract **technique signals only** from a reference video so the Story Writer and Storyboard Artist can learn pacing, hook style, and visual rhythm without copying characters, dialogue, or scenes.

## Steps
1. Run the helper script:
   ```bash
   python3 scripts/analyse_reference.py --input "<url_or_file>" --out-dir "<episode_dir>/reference" --every-sec 1.5
   ```
2. If the URL cannot be downloaded (site blocks downloads, login wall, or rate limit like HTTP 429):
   - **Never** attempt to bypass the block.
   - Ask the user to upload the video file, screenshots, or caption/transcript directly.
3. Inspect the sampled frames (and run `scripts/wrappers/ai_studio_wrapper.py` with Gemini if `GEMINI_API_KEY` is configured).
4. Complete `<episode_dir>/reference/reference-brief.md` covering:
   - First 3-second hook style
   - Average shot length and pacing curve
   - Colour palette and lighting mood
   - Camera habits (push-in, whip pan, static hold, low angle)
   - Music mood and SFX energy shifts
   - Story structure shape
5. **Hard ethics check:** Confirm zero character designs, names, dialogue lines, or signature scenes are copied into `reference-brief.md`. If the user asks for a direct copy of someone else's characters/scenes, politely decline and propose an original version in the same mood.
