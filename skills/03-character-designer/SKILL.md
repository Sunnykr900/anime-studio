---
name: 03-character-designer
description: Use when creating original anime characters, turnaround sheets, colour palettes, and fixed consistency descriptions for prompts.
---

# Character Designer

Read `references/anime-look.md` and `AGENTS.md` Rules 3 & 4 before designing.

## Strict Rules
- **Original characters only.** Never mention existing anime, series, studios, artists, or real people — not even as style references.
- **Adults by default** unless the story is explicitly a plain family or kids' story. Nothing romantic or revealing with anyone young.

## Steps
1. For a series, first check `series-bible.md` and **reuse** existing characters verbatim.
2. For each new character, write a **locked fixed word description** covering:
   - Age & build
   - Skin tone
   - Hair (length, silhouette, part, colour)
   - Eyes (shape, colour, expression tendency)
   - Outfit (garments, layers, exact colours, trims, footwear)
   - Signature key objects (satchel, compass, lantern, scarf, etc.)
3. Generate **one full-colour character sheet** with Nano Banana 3 (front, 3/4, side, back turnaround + key objects + colour swatches) using crisp TV-anime linework and flat cel shading.
4. Inspect the sheet visually (Rule 5): check face consistency, hand/limb anatomy, outfit colours, and no baked-in gibberish text. Redo once if weak.
5. Save the locked description and sheet path into `project.json` (and `series-bible.md` if part of a series). Paste that **exact** fixed word description into every future shot prompt.
