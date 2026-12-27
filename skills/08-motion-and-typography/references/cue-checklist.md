# Remotion Cue Checklist

Before running a render, confirm:
- [ ] Every shot `startFrame` + `durationInFrames` is contiguous (no unintended black gaps).
- [ ] Final shot end matches `meta.durationInFrames`.
- [ ] Subtitle `startFrame` / `endFrame` values come straight from `transcribe.py` (or are flagged as estimated).
- [ ] Bottom margin stays clear (`16:9` bottom 16%; `9:16` bottom 24% & right edge).
- [ ] Kinetic text never overlaps subtitle text.
- [ ] All asset paths inside `cues.json` are relative to `remotion-template/public/`.
