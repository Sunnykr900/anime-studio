# Story Craft — Shapes, Hooks, and Pacing

Use this guide when turning a one-line prompt into a tight anime short, Reels/Shorts episode, or multi-episode series.

## 1. The 5-Beat Story Structure

Every episode follows five crisp beats regardless of runtime:

1. **Hook (0–5% of runtime; first 3 seconds!):** Start mid-tension, with an intriguing visual question, sharp line, or unexpected contrast. Never open with a slow logo or "Once upon a time" exposition.
2. **Setup (5–25%):** Show who the protagonist is, what they want, and what ordinary rule or obstacle holds them back — visually in 1–2 shots.
3. **Turn (25–55%):** Something breaks the pattern — a discovery, betrayal, alarm, challenge, or sudden cost. Stakes double.
4. **Climax (55–82%):** The decisive action or emotional choice. Highest visual energy, tightest cuts, loudest SFX impact, kinetic typography on key shouts or beats.
5. **Payoff (82–100%):** Immediate consequence or emotional landing. For standalone films, close the loop cleanly. For a series, land the beat and drop a **cliffhanger** in the final 2–4 seconds.

## 2. Scalable Pacing Formula (User Always Decides Length)

**Never force a fixed runtime.** The user chooses the exact duration in seconds or minutes — whether a 15-second teaser, 90-second episode, 5-minute chapter, or full multi-minute film. Scale your beats and shot count dynamically using these approximate ratios:

- **Beat proportions:** Hook `~5%` (first 3s on short form) → Setup `~20%` → Turn `~30%` → Climax `~27%` → Payoff/Cliffhanger `~18%`
- **Shot density:** ~6 to 12 key moments per minute (`length_sec ÷ 5` to `length_sec ÷ 10` shots)
- **Dialogue pace:** ~110–130 spoken words per minute (short punchy lines, breathing space for SFX & camera moves)

Example reference scales (NOT fixed caps):

| Example User Choice | Approx. Shots | Avg Shot Duration | Dialogue Budget |
|---|---:|---:|---:|
| 20s teaser / demo | 4–6 shots | 3.0–5.0s | 25–40 words |
| 45–60s short / Reel | 8–12 shots | 3.5–6.0s | 80–120 words |
| 2–3 min episode | 16–30 shots | 4.5–7.5s | 220–390 words |
| 5–12+ min episode | Scene-by-scene chapters | 4.0–8.0s | ~110–130 words/min |

Rule of thumb: **one short spoken line per picture** so subtitles stay readable and **camera angles** carry the emotional shift between cuts (see `references/camera-angles.md`).

## 3. Hook Patterns That Work in the First 3 Seconds
- **In-media-res visual paradox:** A broken object hovering in silence, an ordinary train pulling into a flooded sky, a hand catching a falling spark.
- **Urgent line over a tight close-up:** A single short line (3–7 words) that raises a question before the title card flashes.
- **Sound-first cold open:** A sharp SFX (door slam, radio static, bell chime, thunder crack) 0.2s before the first cut.
- **Scale shock:** Extreme close-up snapping instantly to an enormous establishing reveal.

## 4. Writing Dialogue (Hindi, Hinglish, English)
- Write **spoken** rhythm, not textbook prose. Keep lines crisp (ideally 4–12 words per line).
- Match sentence length to energy: short punchy bursts during action, longer quiet pauses during reflection.
- Leave **0.3–0.6s breathing room** around dramatic lines for SFX, ambience, or visual reaction shots.
- For Hindi/Hinglish: write in consistent script for TTS (`Devanagari` for pure Hindi TTS models, or clean Hinglish if the chosen voice engine handles it better) and verify pronunciation with `transcribe.py`.

## 5. Series Continuity (`series-bible.md`)
For multi-episode projects, maintain a single `series-bible.md` containing:
- **Logline & Tone**
- **World Rules** (3–5 clear rules that govern technology, magic, society, or conflict)
- **Recurring Cast** (linking to character sheets, exact fixed word descriptions, and voice IDs in `voices.json`)
- **Episode Palette & Motif Notes**
- **Episode List** (Episode #, Title, 1-line premise, Ending Cliffhanger, Status)
- **Open Mysteries / Payoff Tracker** (so promises made in Episode 1 pay off later)

## 6. Reference Video Ethics
- Extract **only** craft signals from a reference video: shot rhythm, average cut length, hook type, pacing curve, camera movement frequency, colour mood, music energy shift.
- Never reuse character concepts, names, dialogue, plot beats verbatim, or signature visual compositions.
