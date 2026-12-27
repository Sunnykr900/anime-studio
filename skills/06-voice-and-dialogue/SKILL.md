---
name: 06-voice-and-dialogue
description: Use when casting voices, recording or synthesizing dialogue takes (Hindi/Hinglish/English), picking the cleanest take, and extracting word timings.
---

# Voice and Dialogue

Supports **Hindi**, **Hinglish**, and **English**. Free/open-source Hindi-capable TTS first; ElevenLabs only on free tier or after user approves credits.

## Steps
1. Check or create `voices.json` at the series/episode root so **every character keeps the exact same voice ID across all episodes**.
2. For each dialogue line in `story.md`:
   - Generate **two takes** (`--takes 2`) using `scripts/wrappers/tts_wrapper.py` (or active TTS MCP server).
   - Run `scripts/transcribe.py` on both takes:
     ```bash
     python3 scripts/transcribe.py --audio <take_path> --language hi --fps 24 --out <tx.json>
     ```
   - Compare both transcripts word-for-word against the intended script. **Keep the take that says every word correctly** (and fits the shot duration with 0.2–0.5s buffer).
3. Save winning word timestamps (with `startFrame` / `endFrame`) for `08-motion-and-typography`.
4. Note lip-timing anchors if a shot features a close-up speaking character.
5. **Honest limit:** You cannot hear emotion or accent nuance. Report the transcript accuracy and durations, and remind the user to listen to the winning takes once.
