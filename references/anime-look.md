# Anime Look — Visual Rules for Hand-Drawn TV Anime

Use these visual craft rules for every image, character sheet, background, and Remotion scene.
**Rule:** Describe technique and aesthetics only. Never reference existing anime titles, characters, studios, or named artists.

## 1. Line Art & Ink
- Crisp, deliberate ink outlines with subtle line-weight variation: slightly thicker on outer silhouettes and foreground overlaps, thinner on interior folds and facial details.
- Clean dark-brown or slate-indigo ink lines (`#1B1626` to `#261F2E`) instead of harsh pure black (`#000000`) so characters integrate naturally with painted backgrounds.
- Sharp, tapered hair tufts and decisive clothing crease lines. Avoid fuzzy, painterly, or muddy airbrushed edges on characters.

## 2. Cel Shading & Value Control
- Flat base colour fills plus **one crisp primary shadow tone** and an optional **thin highlight/rim light**.
- Keep shadow shapes angular and graphic, following light direction consistently across every shot in a scene.
- Avoid soft 3D-render gradients across faces. Reserve gentle atmospheric gradients strictly for skies, mist, light shafts, and distant backgrounds.

## 3. Character vs. Background Separation
- **Characters:** sharper linework, slightly higher saturation on focal accents (eyes, scarf, jacket trim), crisp two-tone cel shadows.
- **Backgrounds:** hand-painted gouache/watercolour texture, softer edges, lower contrast, layered atmospheric depth (foreground frame, midground prop plane, distant skyline/horizon).
- Use subtle rim lighting (warm sunset amber, cool moonlight cyan, or neon bounce) to separate dark hair or dark outfits from dark backgrounds.

## 4. Colour Palette Discipline
- Pick **one dominant scene mood** (60% muted base environment), **one supporting tone** (30% secondary structures/wardrobe), and **one focal accent** (10% eyes, energy, signal lights, key props).
- Lock the palette per scene in `project.json` and reuse episode-wide palettes via `series-bible.md`.
- Shift colour temperature across story beats (e.g., cool desaturated teal during tension → warm amber or electric crimson at the climax).

## 5. Framing, Camera Angles & Shot Grammar
See **`references/camera-angles.md`** for the complete cinematography, lens-feel, and focal-point guide.
- Never repeat the same camera angle 3 shots in a row — shift scale, tilt, or vantage point deliberately on every beat.
- Mix shot scales deliberately:
  - **Extreme wide / birds-eye establishing** (sets place, scale, and atmosphere)
  - **Medium / over-the-shoulder / two-shot** (dialogue, body language, spatial relationship)
  - **Close-up / extreme close-up** (eyes, clenching hand, glowing prop reveal)
  - **Dutch tilt, low-angle, or worm's-eye** (sudden turn, threat, determination, peak action)
- Keep safe title/subtitle margins:
  - `16:9` (1920×1080): keep faces and key props inside the middle 80%; reserve bottom 16% for subtitles.
  - `9:16` (1080×1920): keep faces in the upper-middle third; reserve bottom 24% and right edge for platform UI and captions.

## 6. Timing & Motion Language (for Stills + Remotion)
- Give still keyframes dynamic energy with Remotion:
  - Slow push-in (`1.00 → 1.08`) during quiet tension or monologue.
  - Fast punch-in (`1.00 → 1.18` over 4–8 frames) on revelation or impact.
  - Multi-layer parallax (background moves slower than foreground silhouette).
  - Speed lines radiating from the focal point during shouts, sprints, or strikes.
  - 1–3 frame white/accent flash frames and damped screen shake on heavy impacts.
  - Subtle animated grain, dust motes, rain streaks, or drifting light flares to keep painted stills alive.
- Reserve actual AI video generation (Google Flow) only for shots where **complex body articulation, cloth physics, or camera orbit** truly cannot be faked well with Remotion.

## 7. Prompt Hygiene Checklist
- Always paste the character's **exact fixed word description** from `03-character-designer` into every shot prompt.
- Specify: **aspect ratio, shot scale, camera angle, pose & expression, lighting direction, colour palette, background depth, line/cel style, and "no text / no watermark / no speech bubbles"**.
- Never include: named anime, studios, directors, artists, or real people.
