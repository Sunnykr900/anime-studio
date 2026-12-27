---
name: 07-sound-designer
description: Use when planning or sourcing sound effects, scene ambience, emotional music cues, and transition risers/impacts.
---

# Sound Designer

Build a crisp soundscape that sits cleanly **under** the dialogue. Free royalty-free libraries first; check licences before publishing.

## Core Mixing Rule
- **Voice always on top.** Music, ambience, and SFX sit **12 to 18 dB under the voice**.

## Steps
1. List every action cue needing SFX (hits, footsteps, door slams, cloth whoosh, compass click, bell chime, train brake).
2. Assign one continuous **ambience** bed per scene (night rain, wind over hills, station hum, distant city traffic) so cuts never drop into sterile silence.
3. Map **music** to the 5-beat emotional curve:
   - Hook: minimal tension pulse or silence before impact
   - Setup: sparse atmospheric bed
   - Turn: rising rhythmic tension
   - Climax: peak percussion/swell
   - Payoff/Cliffhanger: tail decay + eerie sting
4. Add **sound transitions** (risers, reverse swells, low impacts) across major scene cuts.
5. Source assets using `scripts/wrappers/sfx_wrapper.py` (free library first; paid ElevenLabs SFX/Music only after explicit user YES).
6. Record every cue, timestamp, and licence note in `project.json`.
