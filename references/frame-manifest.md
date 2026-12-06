# Frame sequence manifest

Use Python 3, Pillow and a font covering the captions. Place sheets beside manifest.json and choose a new output directory.

```json
{
  "transparent": false,
  "entries": [
    {"text":"Let me see", "sheet":"frames.png", "grid":[4,4],
     "frames":[[0,0],[1,0],[2,0],[3,0],[2,0],[1,0]],
     "durations_ms":[350,180,300,500,300,180]}
  ]
}
```

```sh
python3 scripts/export_frames.py manifest.json output --font /path/to/font.ttf
```

Use zero-based column and row coordinates in playback order. Durations are milliseconds, at least 10 per frame. Use a fixed grid with consistent margins and distinct frames. Set `transparent` only for reliable source alpha. Add `--pixel-art` for nearest-neighbor scaling. Inspect motion, identity, hands, prop clearance and the loop seam. The exporter writes a GIF directory, index.html and stickers.zip.
