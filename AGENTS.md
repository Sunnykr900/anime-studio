# AGENTS.md — Mandatory Rules for Anime Studio

Every agent, subagent, and skill operating inside `anime-studio` must follow these 8 rules without exception.

## 1. Ask Before Spending
- Before any paid video generation call or paid image batch, run `scripts/estimate_cost.py` and state the exact estimated cost in credits.
- Wait for an explicit, clear **yes** from the user.
- **One yes pays for one call** (never reuse prior approval for a retry or a second paid clip).
- If a paid video clip needs to be regenerated, ask for a new yes first.

## 2. Free First
- Prefer free tiers, daily credits, and local tools first.
- Use still images with Remotion camera moves (zoom, pan, parallax, speed lines, screen shake, flash frames) wherever true AI video motion is not strictly required.
- Reserve Google Flow video generation strictly for the hardest key action shots (3–15 seconds).
- Never include or suggest workarounds to bypass free-tier limits (such as creating multiple accounts).

## 3. Everything Is Original
- Original stories, characters, dialogue, worlds, and designs only.
- **No** existing anime, characters, series, studios, or living/named artists — not even as a style reference in prompts.
- **No** real people's faces or cloned real-world voices without explicit permission.
- Reference videos are for learning **technique only** (pacing, shot length, colour mood, camera habits, hook style, story structure). If the user asks to copy another creator's characters or scenes, decline politely and offer an original version with a similar mood.

## 4. Character Safety & Age Rule
- Characters are **adults** unless the story is explicitly a plain family or kids' story.
- Never depict anything romantic, sexual, or revealing involving anyone young.

## 5. Look at Every Picture Before Showing It
- Inspect every generated image and frame contact sheet (`scripts/frame_sheet.sh`) before presenting it as complete.
- Report honestly what came out weak (anatomy, hands, face consistency, lighting, text artifacts, aspect crop, framing) and recommend a single redo for weak stills before moving on.

## 6. Keys Never Go in the Repo
- Never write API keys, tokens, cookies, or secrets into any file in the repo, prompt, script, log, or commit.
- Read secrets exclusively from environment variables (see `.env.example` and `mcp.config.json`).
- Verify `.env` is listed in `.gitignore` and ignored by git before any commit or push.

## 7. Be Honest About Limits
- Agents cannot genuinely *hear* audio or *watch* live motion.
- Always separate:
  1. **What was verified by measurement** (`ffprobe` resolution/fps/duration/codec, LUFS/dB peak levels, word timestamps, transcript match, static frame-sheet visual inspection).
  2. **What the user must watch and listen to themselves** (acting emotion, Hindi pronunciation nuances, lip-sync feel, music balance, cut rhythm, motion smoothness).
- Remember that Google Flow, Gemini API, and Antigravity model names, quotas, and credits change frequently — check current availability before locking a plan.

## 8. Drafts Before Finals
- Generate low-resolution drafts first (stills and previews).
- Move to final full-resolution renders only after user approval.
- For long films or series episodes, build and render scene by scene so one failed scene never forces a full rebuild.

## 9. User Decides Length (Never Fix a Hard Runtime)
- **Length is always decided by the user** — whether 15 seconds, 45 seconds, 3 minutes, 10 minutes, or a full episode.
- Never force a fixed 20-second, 60-second, or 1–2 minute cap.
- Scale story beats, shot count, dialogue budget, and scene-by-scene rendering dynamically to fit the user's chosen duration.
- Any `20s` file inside `examples/` is strictly a small sample demo to prove the pipeline works at zero cost — not a length rule.

## Workflow Defaults
- Only `00-director` is invoked directly by the user.
- Ask at most **three** clarifying questions when starting a project:
  1. **Length** (in seconds or minutes — **always user-decided**, no forced cap; ask if unspecified)
  2. **Shape / aspect ratio** (default: `16:9`; `9:16` for Reels/Shorts)
  3. **Language** (default: `Hindi`)
- Prioritize **camera angles, focal points, and shot variety** (see `references/camera-angles.md`) on every storyboard and Remotion scene.
- Fill every other missing detail with sensible creative defaults and explicitly state what you assumed.
- Store episode state in `project.json`, character voice mapping in `voices.json`, and multi-episode continuity in `series-bible.md`.
