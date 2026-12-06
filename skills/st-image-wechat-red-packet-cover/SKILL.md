---
name: st-image-wechat-red-packet-cover
description: "Design, simulate and export static WeChat red packet covers. Choose a theme or one of 36 numbered styles."
---

# ST-Image · WeChat red packets

Start with one 3:4 portrait. Honor the subject, colors, greeting and identity references. Consult [36 styles](references/styles.md) if needed. Leave space for avatar, username, greeting and lower button. Keep controls and UI out of the original. Default to no lettering.

1. Show the original and path. Wait for approval before simulating unless the user explicitly asks for the whole workflow.
2. Use Python 3 and Pillow to export a temporary JPEG and overlay the illustrative interface on that exact file. Run from this skill directory.

```sh
python3 scripts/cover_tool.py export original.png upload.jpg
python3 scripts/cover_tool.py preview upload.jpg mockup.png --name "Alex" --greeting "Happy New Year!"
```

3. Supply `--font` for the desired alphabet. Inspect the actual crop and occlusion. Show the mockup, revise the original if needed and confirm before final export. Keep all output filenames distinct from the source.
4. Deliver the original, simulated preview and upload JPEG with their actual sizes. The exporter center-crops, flattens transparency onto white and fits 957 × 1278 under 500,000 bytes. Adjust composition before export if the center crop fails. The current platform determines final placement and acceptance. Never upload the mockup.

## Language and delivery

Use the requested language for conversation and artwork, otherwise follow the conversation, defaulting to English. Support Armenian (hy), including its punctuation. Preserve supplied names and exact copy. For precise text, render a clean base and set type separately with a font supporting the script. Check the actual result at reading size. Honor requests for text-free artwork.

Use the image tool available in the host for generation or edits. Pass the reference files themselves with their roles. If the tool cannot do this, explain what is missing and offer a usable prompt. Only describe outputs that exist. Keep private inputs out of public packages and publish only on explicit request.
