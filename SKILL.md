---
name: st-image-portrait-gif-stickers
description: "Create animated GIF sticker packs from an authorized portrait, pet or original character. Choose a style and theme, plan motion and export loops."
---

# ST-Image · Animated stickers

Ask for a clear reference if missing. Honor the designated identity reference across uploads. Keep existing characters in their current style by default, including nonhuman anatomy. For a new portrait, show a clean character study first and use both it and the source throughout. Do not silently save someone’s likeness or bundle source photos. Use only references the user authorized.

## Pick a style and a theme

Use an explicit choice or custom reference first. If the user wants suggestions, show a small comparison. If they delegate the choice, start portraits in chibi. Lock proportions, face, hair, signature clothes, palette, lighting, materials and line weight across the pack.

1. Chibi uses a large head, simple contour and expressive face.
2. Photographic keeps natural skin and proportions. Label synthetic images accurately.
3. Pixel art uses a limited palette and a consistent grid. Export with `--pixel-art`.
4. Anime uses clean contours and layered shading.
5. Sculpted 3D emphasizes shape, material and light.
6. Doodle uses irregular strokes and lively color that reads at small sizes.
7. Flat graphics use simple geometry and solid colors. Only call editable paths vectors.
8. Line art relies on a small number of strokes and clear silhouettes.
9. Plush uses fabric across the face, limbs and body.
10. Paper collage exposes fibers, cut edges and overlapping articulated pieces.
11. Ink wash combines controlled bleeds, open space and a crisp focal outline.
12. Retro comics combine print colors, ink and readable halftones.

Produce one requested theme at a time, defaulting to everyday conversation. Try work (“On it”, checking a file), AI collaboration (“An idea!”, a bulb flashes), reactions (“Really?”, jaw drops), encouragement (“You’ve got this”, applause), breaks (“Coffee?”, raising a cup) or celebrations (“Happy birthday”, blowing out candles). Localize short, distinct captions. Default to 16 stickers per pack.

## Plan, animate and inspect

1. Give each caption a different gesture, expression, prop, anticipation, peak, hold and return. Use genuine consecutive frames, video or articulated animation. Moving a static layer alone cannot express a character action.
2. Show a few test loops before a batch unless the user already approved or requested the full set. Anchor on the torso or face except for intentional movement. Keep hands, hair, accessories and text in frame. Check jitter, pixel alignment and identity at playback speed. Repair jumps with better frames. Identify rough samples honestly.
3. For sprite sheets, use fixed cells with full margins, consistent framing, no baked lettering and reliable alpha when possible. Define playback and caption timing in the [frame manifest](references/frame-manifest.md) and run [export_frames.py](scripts/export_frames.py). Only use [export_pack.py](scripts/export_pack.py) for explicitly accepted whole-layer motion with the [atlas manifest](references/manifest.md).
4. Aim for 320 × 320 transparent loops around two seconds each. Play every exported GIF, check the seam, edges, contrast, spelling and motion, then verify the ZIP count. Report any background or timing limitations. Deliver individual files, an HTML preview or a ZIP as requested. Build video previews from decoded GIFs. Exclude private character sheets from shared archives.

## Language and delivery

Use the requested language for conversation and artwork, otherwise follow the conversation, defaulting to English. Support Armenian (hy), including its punctuation. Preserve supplied names and exact copy. For precise text, render a clean base and set type separately with a font supporting the script. Check the actual result at reading size. Honor requests for text-free artwork.

Use the image tool available in the host for generation or edits. Pass the reference files themselves with their roles. If the tool cannot do this, explain what is missing and offer a usable prompt. Only describe outputs that exist. Keep private inputs out of public packages and publish only on explicit request.
