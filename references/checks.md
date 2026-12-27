# QA Checks — What to Verify in Every Image, Clip, Audio Track, and Final Render

Follow `AGENTS.md` rules **5 (Look at every picture)** and **7 (Be honest about limits)**.
Always separate **measured/inspected checks** from **checks requiring the user's own eyes and ears**.

## 1. Character Sheet & Still Image Checks
Inspect every generated image visually before approving it:
- [ ] Matches fixed character word description (hair colour/shape, eyes, skin tone, age, outfit, key objects).
- [ ] Adult proportions maintained (unless story is explicitly a plain family/kids' story).
- [ ] Anatomy check: hands/fingers, eyes/alignment, limbs, neck angle, shoulders.
- [ ] No unwanted baked-in text, gibberish signs, watermarks, signatures, or speech bubbles.
- [ ] Style consistency: crisp ink linework + cel shading, consistent with `anime-look.md`.
- [ ] Lighting & colour palette match the target scene mood.
- [ ] Composition leaves safe space for subtitles (`16:9` bottom 16%; `9:16` bottom 24% & right edge).
- [ ] No resemblance to existing copyrighted characters or real people.

**Redo rule:** Redo a weak still **once** with a targeted prompt fix. If it still fails, simplify the pose/framing or ask the user.

## 2. Generated Video Clip Checks (Paid Google Flow Clips)
- [ ] Requested duration matches shot list (3–15s).
- [ ] `ffprobe` confirms valid video stream, expected resolution, fps, and codec.
- [ ] Frame sheet (`scripts/frame_sheet.sh`) shows:
  - [ ] Character face and outfit stay recognizable from first frame to last frame.
  - [ ] No severe warping, duplicated limbs, melting backgrounds, or sudden scene jumps.
  - [ ] Motion direction matches the storyboard arrow/camera note.
- **Redo rule:** Never regenerate a paid video clip without a **new explicit yes** from the user.

## 3. Voice & Transcription Checks
- [ ] Two takes generated per dialogue line (when using TTS).
- [ ] Both takes transcribed with `scripts/transcribe.py`.
- [ ] Keep the take whose transcript matches every intended word most accurately.
- [ ] Check duration fits inside the shot window (with 0.2–0.5s buffer).
- [ ] Confirm `voices.json` keeps the same voice ID per character across scenes and episodes.
- [ ] Peak level below `0 dBFS` (no clipping), minimal dead silence at start/end.

## 4. Audio Mix Checks (`scripts/mix.py`)
- [ ] Voice track is always on top — music and SFX sit **12 to 18 dB under the voice** (ducked cleanly during dialogue).
- [ ] Ambience runs smoothly under each scene with no abrupt digital cuts.
- [ ] Risers/impacts land on scene transitions or key visual beats.
- [ ] Final mix peak normalized safely (e.g., `-1.0 dBTP` ceiling) with no harsh distortion.
- [ ] Measured integrated loudness reported (target `-14` to `-16 LUFS` for web/social).

## 5. Final Render Checks (`ffprobe` + Frame Sheet)
Run both checks on every final MP4:
- [ ] `ffprobe` verifies:
  - Expected resolution (`1920x1080` for `16:9` or `1080x1920` for `9:16`)
  - Expected frame rate (`24` or `30` fps)
  - Expected duration (within ±0.5s of planned timeline)
  - Video codec `h264`, pixel format `yuv420p` (broad player compatibility)
  - Audio stream present (`aac`, `48000 Hz`, stereo)
- [ ] Contact sheet (`scripts/frame_sheet.sh`) inspected visually:
  - [ ] Title card legible and styled cleanly
  - [ ] Subtitles readable, never clipped, no overlapping text
  - [ ] Transitions land smoothly (no accidental black/blank frames)
  - [ ] Speed lines, flashes, and kinetic text sit cleanly over focal points
  - [ ] Consistent colour grading across adjacent shots

## 6. Mandatory Honest Report Format
Every QA report from `09-editor-and-qa` must include two distinct sections:
1. **Verified by measurement & frame inspection:** exact `ffprobe` numbers, audio levels (dB/LUFS), transcript match accuracy, word timestamps count, contact sheet observations, and any weak frames noted.
2. **Please watch and listen once yourself:** acting emotion, Hindi/English pronunciation feel, lip-sync timing feel, music mood and emotional timing, motion smoothness across cuts and pans, and final artistic approval.
