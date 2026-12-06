#!/usr/bin/env python3
"""Install selected repository skills without overwriting existing copies."""

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = {
    "st-image-portrait-gif-stickers": {
        "en": "Photo-to-GIF Stickers",
        "hy": "Շարժական GIF պիտակներ",
        "source": ROOT,
        "items": ("SKILL.md", "LICENSE", "agents", "references", "scripts"),
    },
    "st-image-cinematic-poster": {
        "en": "Cinematic Poster Designer",
        "hy": "Կինոազդագրեր",
        "source": ROOT / "skills" / "st-image-cinematic-poster",
        "items": ("SKILL.md", "LICENSE-ST-Image", "agents", "references", "assets"),
    },
    "st-image-book-cinema": {
        "en": "Books to Cinema",
        "hy": "Գրքից դեպի կինո",
        "source": ROOT / "skills" / "st-image-book-cinema",
        "items": ("SKILL.md", "LICENSE-ST-Image", "agents", "assets"),
    },
    "st-image-wechat-red-packet-cover": {
        "en": "WeChat Red Packet Covers",
        "hy": "WeChat-ի նվերների ծրարներ",
        "source": ROOT / "skills" / "st-image-wechat-red-packet-cover",
        "items": ("SKILL.md", "LICENSE-ST-Image", "agents", "README.md", "LICENSE", "references", "scripts", "assets"),
    },
    "st-image-pet-new-year-portrait": {
        "en": "Pet New Year Portraits",
        "hy": "Ընտանի կենդանիների տոնական դիմանկարներ",
        "source": ROOT / "skills" / "st-image-pet-new-year-portrait",
        "items": ("SKILL.md", "LICENSE-ST-Image", "agents", "scripts", "evals", "assets"),
    },
    "st-image-xhs-design": {
        "en": "Xiaohongshu / REDnote Post Designer",
        "hy": "Սոցիալական ցանցերի կարուսելներ",
        "source": ROOT / "skills" / "st-image-xhs-design",
        "items": ("SKILL.md", "LICENSE-ST-Image", "agents", "styles"),
    },
    "st-image-versatile-cover-designer": {
        "en": "Versatile Cover Designer",
        "hy": "Ստեղծագործական շապիկներ",
        "source": ROOT / "skills" / "st-image-versatile-cover-designer",
        "items": ("SKILL.md", "LICENSE-ST-Image", "agents", "references", "assets"),
    },
}


# Share one license in the checkout and bundle it with each installed skill.
for skill in SKILLS.values():
    skill["sources"] = {
        item: ROOT / "LICENSE" if item == "LICENSE-ST-Image" else skill["source"] / item
        for item in skill["items"]
    }


def install(names, destination, lang="en"):
    # Check the whole request first: --all must not partially overwrite a copy.
    for name in names:
        target = destination / name
        if target.exists() or target.is_symlink():
            raise FileExistsError(f"Already exists: {target}. Back it up and move it, or install only missing skills." if lang == "en" else f"Արդեն գոյություն ունի՝ {target}։ Պահուստավորեք կամ ընտրեք միայն բացակայող գործիքները։")
        skill = SKILLS[name]
        for item in skill["items"]:
            source = skill["sources"][item]
            if not source.exists():
                raise FileNotFoundError(f"Missing skill file: {source}" if lang == "en" else f"Ֆայլը բացակայում է՝ {source}")

    destination.mkdir(parents=True, exist_ok=True)
    for name in names:
        skill = SKILLS[name]
        target = destination / name
        target.mkdir()
        try:
            for item in skill["items"]:
                source = skill["sources"][item]
                if source.is_dir():
                    shutil.copytree(source, target / item, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
                else:
                    shutil.copy2(source, target / item)
        except Exception:
            shutil.rmtree(target)
            raise
        print(f"{'Installed' if lang == 'en' else 'Տեղադրվեց՝'} {name} → {target}")
    print("Start a new Codex conversation and invoke the skill by its $name." if lang == "en" else "Բացեք նոր զրույց Codex-ում ու նշեք գործիքի անունը $ նշանով։")


def main():
    parser = argparse.ArgumentParser(description="Install ST-Image")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--list", action="store_true", help="List available skills")
    group.add_argument("--all", action="store_true", help="Install all skills")
    group.add_argument("--skill", action="append", choices=SKILLS, help="Install a skill; repeatable")
    parser.add_argument("--destination", type=Path, default=Path.home() / ".codex" / "skills", help="Install directory")
    parser.add_argument("--lang", choices=("en", "hy"), default="en", help="Output language (default en, Armenian hy)")
    args = parser.parse_args()

    if args.list:
        for name, skill in SKILLS.items():
            print(f"{name}  —  {skill[args.lang]}")
        return 0

    names = list(SKILLS) if args.all else list(dict.fromkeys(args.skill))
    try:
        install(names, args.destination.expanduser(), args.lang)
    except (OSError, shutil.Error) as error:
        print(f"{'Installation failed: ' if args.lang == 'en' else 'Տեղադրումը ձախողվեց՝ '}{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
