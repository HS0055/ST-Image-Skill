# Atlas manifest

Use Python 3, Pillow and a font covering the captions. Place sheets beside manifest.json and choose a new output directory.

```json
{
  "title": "My AI buddy",
  "count": 2,
  "groups": [{
    "name": "Everyday",
    "atlas": "atlas.png",
    "grid": [2, 1],
    "ink": "#36435B",
    "tint": "#8FE2F0",
    "background": "#F7FAFB",
    "entries": [
      {"text":"An idea!", "cell":[0,0], "motion":"jump", "icon":"spark"},
      {"text":"Good night", "cell":[1,0], "motion":"breathe", "icon":"sleep"}
    ]
  }]
}
```

```sh
python3 scripts/export_pack.py manifest.json output --font /path/to/font.ttf
```

Set count to the exact number of unique captions. Use zero-based column and row or a pixel crop [left, top, right, bottom]. This exporter applies whole-layer motion. It produces 24 frames at 80 ms per frame. Add `--preview` with FFmpeg for a silent MP4 made from the actual loops, up to 16 per page. Adjust workers with `--jobs 2` and select TTC faces with `--font-index`.

Motions include nod, jump, sway, startle, tremble, ponder, breathe, stomp, rush, peek, pulse, pop, offer, lean, droop and dance.

Icons include spark, heart, tear, check, question, alert, sleep, steam, note, cross, bubble, dots, bolt, arrow, petal and none.
