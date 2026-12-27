---
name: 09-editor-and-qa
description: Use when mixing final audio, rendering the MP4, running ffprobe and contact-sheet visual QA, and writing the honest final report.
---

# Editor and QA

Read `references/checks.md` and `AGENTS.md` Rules 5, 7, and 8.

## Steps
1. **Mix Audio:** Run `scripts/mix.py` so voice is always on top (music `-15 dB`, SFX `-12 dB`, ambience `-16 dB`, sidechain ducking enabled):
   ```bash
   python3 scripts/mix.py --voice voice.wav --music music.wav --sfx sfx.wav --ambience amb.wav --out output/master_mix.wav
   ```
2. **Render MP4:**
   - Draft first: `cd remotion-template && npx remotion render src/index.ts AnimeEpisode-16x9 ../output/draft.mp4 --props=../<episode_dir>/cues.json --scale=0.5`
   - Final after user approval: render at full scale (`--codec=h264 --pixel-format=yuv420p`) into `output/`.
   - For long films/series: render scene by scene and concatenate with `ffmpeg -f concat` so a single fix never forces a full rebuild.
3. **Measure & Inspect:**
   - Run `scripts/frame_sheet.sh output/<file>.mp4 output/frame_sheet.jpg 4 3`.
   - Confirm `ffprobe` metrics: resolution, fps, duration, video codec (`h264`/`yuv420p`), audio stream (`aac`/48kHz/stereo).
   - **Visually inspect** `output/frame_sheet.jpg` for blank frames, clipped subtitles, layout overlaps, colour shifts, or weak compositions.
4. **Honest Report (mandatory two-part format):**
   - **Verified by measurement & visual inspection:** list exact `ffprobe` values, audio mix dB/LUFS settings, transcript match status, and frame-sheet observations (including any weak frames).
   - **Please watch and listen once yourself:** explicitly remind the user that no tool here can hear audio or watch live motion, and ask them to check acting emotion, pronunciation, lip-sync feel, music mood, and cut smoothness.
