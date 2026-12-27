# Anime Studio

One short prompt — optionally with a reference video link — produces a finished, production-level anime film or series episode: story, original characters, storyboard, video shots, voices, sound effects, music, typography, transitions, and final edit.

Everything is controlled from **Google Antigravity** using a free-first, consent-gated pipeline. No paid credits are ever spent without asking first.

## What You Give It
- A one-line story idea or short prompt.
- **Length (you decide!):** Any duration in seconds or minutes — a short Reel, 90-second teaser, 5-minute short, or full multi-minute episode. **No fixed 20s, 60s, or 1–2 min cap.**
- **Optional:** a reference video link (YouTube, Instagram, or a local file) — analysed for pacing, shot rhythm, hook style, camera habits, and colour mood only. Never copied.
- **Optional:** aspect ratio (`16:9` default, `9:16` for Reels/Shorts), language (default `Hindi`), target audience.

## Repository Structure

```text
anime-studio/
  .github/workflows/ci.yml   # Automated DevOps CI (syntax, validation, Remotion build, secret scan)
  README.md                  # What it is, install, first run, GitHub push guide
  AGENTS.md                  # Mandatory rules every agent follows (incl. flexible length rule)
  mcp.config.json            # MCP servers: flow, nano-banana, ai-studio, tts, sfx
  .env.example               # Environment variable key names only (no values)
  .gitignore                 # Keeps .env, node_modules, and output/ out of git
  requirements.txt           # Optional Python packages (free/open-source)
  skills/
    00-director/             # Master skill: runs the whole pipeline at your chosen length
    01-reference-analyst/    # Analyses a reference link or local file
    02-story-writer/         # Scalable 5-beat story, hooks, cliffhangers, series bible
    03-character-designer/   # Original character sheets + fixed word descriptions
    04-storyboard-artist/    # Shot list focused on camera angles, focal points & lens depth
    05-visual-generator/     # Nano Banana 3 images, Flow action clips, redo rules
    06-voice-and-dialogue/   # Casting, 2 takes per line, transcription, voices.json
    07-sound-designer/       # SFX, ambience, emotional music curve, transitions
    08-motion-and-typography/# Remotion scenes, camera rig, focal zoom, Dutch tilt, FX
    09-editor-and-qa/        # Audio mix, MP4 render, ffprobe, frame sheet, report
  remotion-template/         # Ready Remotion project (camera angles, focal zoom, FX, subtitles)
  scripts/
    analyse_reference.py     # Download/read reference video, sample frames, transcribe
    transcribe.py            # Word-level timestamps from audio
    mix.py                   # Mix voice, music, SFX (voice always 12-18 dB on top)
    frame_sheet.sh           # Contact sheet of frames for visual QA
    estimate_cost.py         # Credit estimator run before any paid call
    validate_project.py      # DevOps validator: schema, timeline, angle variety, secret scan
    wrappers/                # Small Python wrappers for MCP/API connections
  references/
    anime-look.md            # Visual rules for hand-drawn Japanese TV anime style
    camera-angles.md         # Full anime cinematography, angle progression & lens guide
    story-craft.md           # Scalable story shapes, hooks & pacing for any runtime
    checks.md                # Visual, audio, and render QA checklist
  examples/
    zero-cost-20s-demo/      # Optional 20s sample proof-of-pipeline (NOT a length limit)
  output/                    # Final renders go here (ignored by git)
```

## Tools & Connections

All connections are listed in `mcp.config.json` and read API keys **only** from environment variables.

| Part | Free or Low-Cost Route | Limit to Expect |
|---|---|---|
| Images (character sheets, keyframes, backgrounds) | Nano Banana 3 in Google Flow / Gemini API | Daily cap per model; higher on Google AI Pro |
| Video shots (action only, 3–15s) | Google Flow (Omni Flash 1.2 / Veo 3.1 Lite) daily credits first, then monthly pool | ~50 credits/day + monthly pool on Pro; check live limits |
| Still-image scenes | Camera angles, focal-point zoom, Dutch tilt, whip-pans, parallax & speed lines in Remotion | None — runs locally |
| Reference analysis & QA | Google AI Studio (Gemini API) + `yt-dlp` + `ffmpeg` | Free tier rate limits |
| Voice | ElevenLabs free tier or open-source Hindi-capable TTS (e.g., edge/Piper/Coqui) | Credit and licence limits |
| Music & SFX | Free libraries or generator free tier (check licence before posting) | Attribution/commercial licence rules |
| Editing & typography | Remotion, `ffmpeg`, Python | Free |
| Local video (optional) | Wan or LTX on local GPU | 4 GB VRAM (e.g. RTX 2050) gives very short, low-res clips |

> **No limit bypasses:** This repo never includes tricks to bypass free-tier limits (such as creating multiple accounts).

## Installation & Antigravity Setup

1. **Install prerequisites:**
   - **Node.js 18+** (`node -v`)
   - **Python 3.10+** (`python3 --version`)
   - **ffmpeg & ffprobe** (`ffmpeg -version`)
   - Optional: `yt-dlp` (for downloadable reference links) and `faster-whisper` or `openai-whisper` (for local word-level transcription).
2. **Open in Google Antigravity:** Open the `anime-studio/` folder as a workspace.
3. **Configure environment variables (keys never go in git):**
   ```bash
   cp .env.example .env
   ```
   Fill in only the keys you have in `.env` (Gemini/AI Studio, Google Flow if used, ElevenLabs if used).
4. **Install Python dependencies (optional helpers):**
   ```bash
   pip install -r requirements.txt
   ```
5. **Install Remotion dependencies:**
   ```bash
   cd remotion-template && npm install
   ```
6. **Register MCP servers from `mcp.config.json`:**
   - Servers are listed for `flow`, `nano-banana`, `ai-studio`, `tts`, and `sfx`.
   - Where a dedicated MCP server is not yet installed, the repo includes lightweight Python wrapper scripts in `scripts/wrappers/` (with safe `--dry-run` defaults and explicit spend gating).

## First Run & Automated Checks

### Option A: Run the full local QA / DevOps checks on the sample demo
```bash
# Validate schema, timeline continuity, camera-angle variety, and secret hygiene
python3 scripts/validate_project.py \
  --project examples/zero-cost-20s-demo/project.json \
  --cues examples/zero-cost-20s-demo/cues.json \
  --assets-root remotion-template/public

# Estimate cost (should show 0 paid credits)
python3 scripts/estimate_cost.py --project examples/zero-cost-20s-demo/project.json --require-zero

# Typecheck & bundle the Remotion composition
cd remotion-template && npm run typecheck && npm run build
```

### Option B: Start a new film or episode at ANY length you choose
Open an agent session and type:
```text
Use the director skill. Make a <duration, e.g. 45 second / 3 minute / 10 minute> anime about <one line>.
```
Optionally add a reference link next to the prompt.

## Long Form & Series

Episode length is **always chosen by you** (short Reel, micro-episode, 5–10 min chapter, or longer film). The Director maintains `series-bible.md` so every episode reuses the exact same:
- character sheets and fixed word descriptions,
- voice IDs (`voices.json`),
- colour palette, camera-angle motifs, and visual style rules.

For longer films, the Director builds scene by scene, renders each scene independently, and concatenates them at the end with `ffmpeg` — so one failed scene never forces a full redo.

## Push to GitHub

1. Create an empty repository on GitHub named `anime-studio`.
2. Double-check that `.env` is ignored before committing:
   ```bash
   git check-ignore -v .env
   ```
3. Initialize and push:
   ```bash
   git init
   git add .
   git commit -m "first version"
   git branch -M main
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

## Honest Limits

- Google Flow and Antigravity features, credits, and model names change frequently. Always verify current quotas and available models before planning a film.
- Free video generation is slow and short; expect most shots to be high-craft still images animated with Remotion camera moves, parallax, speed lines, and kinetic typography.
- Reference links can only be downloaded where the site and its terms allow. Otherwise upload the video file directly.
- No automated script or agent here can genuinely *hear* audio or *watch* live motion. Automated QA checks measurements (resolution, codec, duration, loudness, contact-sheet frames). You must watch and listen to each finished film once.
