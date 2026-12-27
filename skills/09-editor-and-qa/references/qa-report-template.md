# Honest QA Report Template

## 1. Verified by Measurement & Frame Inspection
- **Output file:** `output/<name>.mp4`
- **Resolution / FPS / Duration:** `<W>x<H> @ <fps> fps, <sec>s`
- **Codecs:** video `<codec>/<pix_fmt>`, audio `<codec>/<sample_rate>/<channels>`
- **Audio Mix:** voice `0 dB` (sidechain trigger), music `<dB>`, SFX `<dB>`, ambience `<dB>`, target `<LUFS> LUFS`
- **Transcript / Timing Source:** `<measured-faster-whisper | estimated-proportional-fallback>`
- **Frame Sheet Observations (`output/frame_sheet.jpg`):**
  - Title card: ...
  - Subtitles & kinetic text: ...
  - Weak frames or artifacts noticed: ...

## 2. Please Watch and Listen Once Yourself
Automated tools cannot hear audio or judge live motion. Before publishing, please check:
- Hindi/English pronunciation and natural delivery
- Music emotional curve and loudness feel against dialogue
- Transition smoothness and camera motion energy
- Final creative pacing and cliffhanger punch
