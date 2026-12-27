# Camera Angles & Cinematography Guide

Visual craft alone is not enough — **camera angle and focal-point motion** carry the emotion, power dynamics, and energy of every anime shot. Use this guide in `04-storyboard-artist`, `05-visual-generator`, and `08-motion-and-typography`.

> **Golden Variety Rule:** Never stack **3 or more consecutive shots** with the same `cameraAngle`. Vary angle, shot scale, and lens depth deliberately to keep the sequence cinematic.

## 1. Core Anime Camera Angle Library

| `cameraAngle` ID | Lens Feel | Emotional Purpose | Best Story Beat | Recommended Remotion Move |
|---|---|---|---|---|
| `eye-level` | 35–50mm | Honest connection, grounding, dialogue clarity | `setup`, calm dialogue | `push-in` or `drift` |
| `low-angle` | 24–35mm | Heroic power, threat, determination, towering scale | `hook`, `climax` | `punch-in` or `crane-up` |
| `high-angle` | 24–35mm | Vulnerability, isolation, strategy overview | `setup`, `turn` | `pull-out` or `crane-down` |
| `worms-eye` | 16–24mm | Extreme awe, unstoppable momentum, giant architecture | `climax`, `payoff` | `crane-up` + `speedLines` |
| `birds-eye` | 18–28mm | Fate, loneliness, vast world geography | `hook` (establish), `payoff` | `pull-out` or `drift` |
| `dutch-tilt` | 28–50mm | Unease, shock, danger, unstable mind, sudden twist | `turn`, `climax` | `dutch-push` |
| `over-the-shoulder` | 50–85mm | Spatial relationship, confrontation, POV empathy | `setup`, `turn` | `pan-left`/`pan-right` + `rackFocus` |
| `pov` | 24–35mm | First-person immersion, discovery, reaching out | `hook`, `turn` | `zoom-to-focal` |
| `extreme-close-up` | 85–135mm | Micro-emotion (eyes, trembling hand, glowing prop) | `hook`, `turn`, `climax` | `zoom-to-focal` or `punch-in` |
| `two-shot` | 35–50mm | Alliance, tension, silence between two adults | `setup`, `payoff` | `drift` or slow `push-in` |
| `tracking-side` | 35mm | Speed, pursuit, journey momentum | `climax` | `whip-pan-left`/`whip-pan-right` + `speedLines` |
| `silhouette-backlight` | 35–85mm | Mystery, dramatic entrance, cliffhanger reveal | `hook`, `payoff` | `pull-out` + `cinemaBars` |

## 2. Focal Point Targeting (`focalPoint: { x, y }`)
Do **not** always zoom into the dead center (`50, 50`). Set `focalPoint` (percentage coordinates `0–100`) to the story target:
- Character's eyes: typically `{ "x": 52, "y": 30 }`
- Glowing prop or hand (e.g., compass, bell, blade): exact pixel percentage of that object
- Approaching train / horizon bridge: vanishing-point coordinates

In Remotion, `focalPoint` drives `transformOrigin` so every `push-in`, `punch-in`, and `zoom-to-focal` lands cleanly on the dramatic anchor.

## 3. Classic Anime Angle Progression (Mini Formula)
For any scene (whether 15 seconds or 15 minutes), chain angles so **scale and power shift on every cut**:
1. **Anchor wide** (`birds-eye` or `eye-level` establishing) → sets space & light
2. **Approach medium** (`over-the-shoulder` or `two-shot`) → connects character to space
3. **Tension tighten** (`dutch-tilt` or `extreme-close-up`) → reveals twist/clue
4. **Power release** (`low-angle` / `worms-eye` / `tracking-side` + `cinemaBars`) → delivers action peak
5. **Breathe out** (`silhouette-backlight` or `high-angle` `pull-out`) → emotional landing or cliffhanger

## 4. Screen Direction & Continuity Rules
- **180° Line Rule:** If Character A faces right and Character B faces left, keep the camera on that same side of the axis unless you insert a neutral cutaway or whip-pan transition.
- **Matching Motion:** When a character runs left-to-right in Shot N, keep them moving left-to-right in Shot N+1 (unless deliberately reversing for impact).
- **Safe Margins:** Keep eyes and key props inside the safe frame (`16:9`: bottom 16% clear for subtitles; `9:16`: bottom 24% & right edge clear).
- **Cinema Bars (`cinemaBars: true`):** Reserve subtle widescreen letterbox bars for `hook` reveals, `climax` action bursts, or `payoff` cliffhangers — never leave them static on mundane exposition unless the whole episode chooses that aesthetic.

## 5. Writing Camera Angles Into Visual Prompts
Always state **three concrete camera facts** in every Nano Banana 3 / Google Flow prompt:
1. **Angle:** e.g., `low-angle heroic worm's-eye view`, `15-degree Dutch tilt`
2. **Shot scale & lens feel:** e.g., `wide 24mm perspective with strong foreshortening`, `tight 85mm close-up with shallow background blur`
3. **Foreground/midground/background depth:** e.g., `rain-slick rail edge in foreground, Aarav dominating midground, towering bridge vanishing into misty sky`
