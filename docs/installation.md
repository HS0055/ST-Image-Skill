[ST-Image](../README.md) · [Հայերեն](../README.hy.md)

# 🚀 Install ST-Image

Install all seven skills or select the ones you want. These instructions are for Codex on macOS or Linux with Git and Python 3. The installer defaults to `~/.codex/skills/`; it does not install image-generation tools, Pillow, FFmpeg or other optional dependencies.

## 1. Get the collection

```bash
git clone https://github.com/HS0055/ST-Image-Skill.git
cd ST-Image-Skill
```

If you already cloned the repository, use that folder rather than cloning over it. If you already installed skills, use the [update guide](updating.md) instead of reinstalling over them.

## 2. Install skills

List available skills in English:

```bash
python3 scripts/install_skills.py --list --lang en
```

Install everything:

```bash
python3 scripts/install_skills.py --all --lang en
```

Or install one skill (replace the name with one from the table):

```bash
python3 scripts/install_skills.py --skill st-image-portrait-gif-stickers --lang en
```

| Skill | Invocation name |
| --- | --- |
| [Photo-to-GIF Stickers](portrait-gif-stickers.md) | `$st-image-portrait-gif-stickers` |
| [Cinematic Poster Designer](st-image-cinematic-poster.md) | `$st-image-cinematic-poster` |
| [Books to Cinema](st-image-book-cinema.md) | `$st-image-book-cinema` |
| [WeChat Red Packet Covers](st-image-wechat-red-packet-cover.md) | `$st-image-wechat-red-packet-cover` |
| [Pet New Year Portraits](st-image-pet-new-year-portrait.md) | `$st-image-pet-new-year-portrait` |
| [Xiaohongshu / REDnote Post Designer](st-image-xhs-design.md) | `$st-image-xhs-design` |
| [Versatile Cover Designer](st-image-versatile-cover-designer.md) | `$st-image-versatile-cover-designer` |

**Existing skills are never overwritten by the installer.** With `--all`, it checks all destinations before copying and stops if any already exist. To install only something new, use `--skill`. To replace an existing installation, first back it up and move it, or use the [update guide](updating.md).

English is the default. Use `--lang hy` for Armenian messages. The skill follows your request for the language of the artwork.

## 3. Check your tools

Generating or editing images requires a compatible image tool that can access the necessary references. Animated GIF production may also require Pillow, FFmpeg or other tools. Text, subject consistency, transparency, animation and output dimensions should be checked in the actual result.
