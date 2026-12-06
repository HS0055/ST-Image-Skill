---
name: st-image-pet-new-year-portrait
description: "Generate consistent New Year pet portraits from real pet photos. Support zodiac themes, individual images and optional contact sheets."
---

# ST-Image · Festive pet portraits

Ask for a clear front or three-quarter face if missing, blurred or obscured. Use optional side and rear views only for the same pet. Confirm uncertain identities. Prioritize eyes, markings, ears, proportions, coat and face. Prefer observed angles when only one view exists.

1. Follow the user’s colors, props and constraints. Default to festive red, warm white and restrained gold. White, red and black-and-gold studio sets may include arches, plinths and seasonal props. Light dark faces and preserve white fur detail. Add a zodiac animal, year, text, other pets or people only as requested.
2. Plan nine separate 3:4 portraits unless otherwise requested. Vary framing, angles, poses and props naturally. Use no more than two similar poses. Keep the face recognizable, avoid extreme crops and include a festive element in each frame.
3. Supply actual identity references for each call. Use the built-in image tool when available. If asked for a preview, first make one white 3:4 board with nine equal cells, consistent gutters, no numbers and no watermark. The board color is independent of the studio background.
4. For approved selections, supply both the original pet photos and the chosen board. Describe the cell, pose and props. Generate one complete image per selection and save in reading order. Never upscale cropped thumbnails as originals.
5. Inspect identity, eyes, anatomy, pose variation, fur, edges, theme and dimensions. Redo mismatches and report actual sizes. Deliver numbered files and the requested bundle.

For a preview board only, `python3 scripts/fit_white_canvas.py input.png output.png` fits a new 1200 × 1600 white canvas. Alternate `--width` and `--height` values must be 3:4. Keep individual portraits full bleed.

## Language and delivery

Use the requested language for conversation and artwork, otherwise follow the conversation, defaulting to English. Support Armenian (hy), including its punctuation. Preserve supplied names and exact copy. For precise text, render a clean base and set type separately with a font supporting the script. Check the actual result at reading size. Honor requests for text-free artwork.

Use the image tool available in the host for generation or edits. Pass the reference files themselves with their roles. If the tool cannot do this, explain what is missing and offer a usable prompt. Only describe outputs that exist. Keep private inputs out of public packages and publish only on explicit request.
