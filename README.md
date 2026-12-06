# ST-Image

**English** · [Հայերեն](README.hy.md)

Seven image skills for Codex. Turn a brief or a reference photo into a carousel, a cover, a film poster, a set of pet portraits or animated stickers. The skills guide an image tool already available in your session. They do not bundle a model or set up API billing.

![Three examples of editorial covers](previews/st-image-versatile-cover-designer/example-01.png)

## Install

From a terminal with Git and Python 3 on macOS or Linux, run

```sh
git clone https://github.com/HS0055/ST-Image-Skill.git
cd ST-Image-Skill
python3 scripts/install_skills.py --all
```

Open a new Codex conversation and try this prompt with a product photo attached.

> Use $st-image-xhs-design to tease our new product in five 4:5 slides. Write in Armenian. Show me one cover first and wait for my feedback.

To install only the carousel skill, replace the last command with `python3 scripts/install_skills.py --skill st-image-xhs-design`. Existing folders are preserved. [Installation options](docs/installation.md) · [Updates and backups](docs/updating.md)

## Choose a skill

| Task | Command | What you can choose |
| --- | --- | --- |
| [Social carousels](docs/st-image-xhs-design.md) | `$st-image-xhs-design` | Scrapbook, minimal product or bold type, with a preview before final pages. |
| [Creative covers](docs/st-image-versatile-cover-designer.md) | `$st-image-versatile-cover-designer` | Select from 99 numbered styles or ask for a recommendation. |
| [Film posters](docs/st-image-cinematic-poster.md) | `$st-image-cinematic-poster` | Choose one of 36 compositions for a concept, prompt or finished poster. |
| [Books to cinema](docs/st-image-book-cinema.md) | `$st-image-book-cinema` | Start with a book or a passage and decide how much to reveal. |
| [Animated stickers](docs/portrait-gif-stickers.md) | `$st-image-portrait-gif-stickers` | Combine 12 styles with six chat themes and export looping GIFs. |
| [Festive pet portraits](docs/st-image-pet-new-year-portrait.md) | `$st-image-pet-new-year-portrait` | Request a contact sheet or individual portraits using your pet’s photos. |
| [WeChat red packets](docs/st-image-wechat-red-packet-cover.md) | `$st-image-wechat-red-packet-cover` | Choose from 36 directions, inspect a mockup and export the upload image. |

## Explore the layouts

| [Film poster compositions](skills/st-image-cinematic-poster/references/layouts.md) | [Creative cover styles](skills/st-image-versatile-cover-designer/references/style-catalog.md) |
| --- | --- |
| ![Nine character-led poster compositions](skills/st-image-cinematic-poster/assets/poster-layouts-01-09.png) | ![Nine editorial covers](skills/st-image-versatile-cover-designer/assets/previews/01-09.png) |

## Language and tools

English is the default for the installer and updater. Add `--lang hy` for Armenian messages. Ask for the artwork language in your prompt. For exact lettering, inspect the result and use a separate type layer when needed.

Image generation needs a compatible host tool. Local export utilities use Pillow. The optional MP4 preview also needs FFmpeg. Installation copies the skills into `~/.codex/skills/` without installing dependencies or changing credentials.

[Run the tests](docs/testing.md) · [MIT license](LICENSE) · [Sticker helper license](references/third-party-LICENSE) · [Red packet license](skills/st-image-wechat-red-packet-cover/LICENSE)
