import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / "scripts" / "install_skills.py"


class InstallationTests(unittest.TestCase):
    def run_installer(self, destination, *args):
        return subprocess.run(
            [sys.executable, str(INSTALLER), *args, "--destination", str(destination)],
            capture_output=True,
            text=True,
        )

    def test_english_install_and_conflict_are_safe(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-book-cinema", "--lang", "en")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Installed", result.stdout)
            original = (target / "st-image-book-cinema/SKILL.md").read_bytes()
            conflict = self.run_installer(target, "--all", "--lang", "en")
            self.assertNotEqual(conflict.returncode, 0)
            self.assertIn("Already exists", conflict.stderr)
            self.assertEqual((target / "st-image-book-cinema/SKILL.md").read_bytes(), original)
            self.assertFalse((target / "st-image-cinematic-poster").exists())

    def test_install_all_and_required_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--all")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((target / "st-image-portrait-gif-stickers/SKILL.md").is_file())
            self.assertTrue((target / "st-image-portrait-gif-stickers/scripts/export_frames.py").is_file())
            self.assertTrue((target / "st-image-portrait-gif-stickers/references/frame-manifest.md").is_file())
            self.assertTrue((target / "st-image-cinematic-poster/SKILL.md").is_file())
            self.assertTrue((target / "st-image-cinematic-poster/references/layouts.md").is_file())
            self.assertTrue((target / "st-image-cinematic-poster/assets/poster-layouts-28-36.png").is_file())
            self.assertTrue((target / "st-image-cinematic-poster/assets/poster-layouts-01-09.png").is_file())
            self.assertTrue((target / "st-image-book-cinema/SKILL.md").is_file())
            self.assertEqual(len(list((target / "st-image-book-cinema/assets").glob("[0-9]*.md"))), 4)
            red_packet = target / "st-image-wechat-red-packet-cover"
            self.assertTrue((red_packet / "SKILL.md").is_file())
            self.assertTrue((red_packet / "scripts/cover_tool.py").is_file())
            self.assertTrue((red_packet / "references/styles.md").is_file())
            self.assertTrue((red_packet / "LICENSE").is_file())
            self.assertEqual(len(list((red_packet / "assets/style-gallery").glob("*.md"))), 4)
            pet = target / "st-image-pet-new-year-portrait"
            self.assertTrue((pet / "SKILL.md").is_file())
            self.assertTrue((pet / "scripts/fit_white_canvas.py").is_file())
            self.assertTrue((pet / "evals/evals.json").is_file())
            self.assertEqual(len(list((pet / "assets").glob("*.png"))), 4)
            xhs = target / "st-image-xhs-design"
            self.assertTrue((xhs / "SKILL.md").is_file())
            self.assertTrue((xhs / "styles/scrapbook/STYLE.md").is_file())
            self.assertTrue((xhs / "styles/scrapbook/references/content-and-layout.md").is_file())
            self.assertTrue((xhs / "styles/scrapbook/assets/direction.md").is_file())
            self.assertTrue((xhs / "styles/minimal-product/STYLE.md").is_file())
            self.assertTrue((xhs / "styles/minimal-product/references/layout-and-content.md").is_file())
            self.assertTrue((xhs / "styles/minimal-product/assets/direction.md").is_file())
            self.assertTrue((xhs / "styles/bold-color/STYLE.md").is_file())
            self.assertTrue((xhs / "styles/bold-color/references/layout-and-content.md").is_file())
            self.assertTrue((xhs / "styles/bold-color/assets/direction.md").is_file())
            covers = target / "st-image-versatile-cover-designer"
            self.assertTrue((covers / "SKILL.md").is_file())
            self.assertTrue((covers / "references/style-catalog.md").is_file())
            self.assertEqual(len(list((covers / "assets/previews").glob("*.png"))), 11)
            self.assertFalse((target / "st-image-portrait-gif-stickers/.git").exists())
            self.assertFalse((target / "st-image-portrait-gif-stickers/skills").exists())

    def test_existing_skill_is_preserved_and_all_does_not_partially_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            existing = target / "st-image-cinematic-poster"
            existing.mkdir(parents=True)
            (existing / "SKILL.md").write_text("preserve the original", encoding="utf-8")
            result = self.run_installer(target, "--all")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual((existing / "SKILL.md").read_text(encoding="utf-8"), "preserve the original")
            self.assertFalse((target / "st-image-portrait-gif-stickers").exists())
            self.assertFalse((target / "st-image-book-cinema").exists())
            self.assertFalse((target / "st-image-wechat-red-packet-cover").exists())
            self.assertFalse((target / "st-image-pet-new-year-portrait").exists())
            self.assertFalse((target / "st-image-xhs-design").exists())
            self.assertFalse((target / "st-image-versatile-cover-designer").exists())

    def test_install_stickers_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-portrait-gif-stickers")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((target / "st-image-portrait-gif-stickers/scripts/export_frames.py").is_file())
            self.assertFalse((target / "st-image-cinematic-poster").exists())

    def test_install_posters_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-cinematic-poster")
            self.assertEqual(result.returncode, 0, result.stderr)
            skill = target / "st-image-cinematic-poster"
            self.assertTrue((skill / "references/layouts.md").is_file())
            self.assertEqual(len(list((skill / "assets").glob("poster-layouts-*.png"))), 4)
            self.assertFalse((target / "st-image-portrait-gif-stickers").exists())

    def test_install_book_cinema_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-book-cinema")
            self.assertEqual(result.returncode, 0, result.stderr)
            skill = target / "st-image-book-cinema"
            self.assertTrue((skill / "agents/openai.yaml").is_file())
            self.assertEqual(len(list((skill / "assets").glob("[0-9]*.md"))), 4)
            self.assertFalse((target / "st-image-cinematic-poster").exists())

    def test_install_red_packet_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-wechat-red-packet-cover")
            self.assertEqual(result.returncode, 0, result.stderr)
            skill = target / "st-image-wechat-red-packet-cover"
            self.assertTrue((skill / "scripts/cover_tool.py").is_file())
            self.assertEqual(len(list((skill / "assets/style-gallery").glob("*.md"))), 4)
            self.assertFalse((target / "st-image-cinematic-poster").exists())

    def test_install_pet_portrait_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-pet-new-year-portrait")
            self.assertEqual(result.returncode, 0, result.stderr)
            skill = target / "st-image-pet-new-year-portrait"
            self.assertTrue((skill / "scripts/fit_white_canvas.py").is_file())
            self.assertEqual(len(list((skill / "assets").glob("*.png"))), 4)
            self.assertFalse((target / "st-image-cinematic-poster").exists())

    def test_install_xhs_design_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-xhs-design")
            self.assertEqual(result.returncode, 0, result.stderr)
            skill = target / "st-image-xhs-design"
            self.assertTrue((skill / "styles/scrapbook/STYLE.md").is_file())
            self.assertTrue((skill / "styles/scrapbook/assets/layout-skeleton.png").is_file())
            self.assertTrue((skill / "styles/minimal-product/STYLE.md").is_file())
            self.assertTrue((skill / "styles/minimal-product/assets/nine-page-layout.png").is_file())
            self.assertTrue((skill / "styles/bold-color/STYLE.md").is_file())
            self.assertTrue((skill / "styles/bold-color/assets/nine-page-layout.png").is_file())
            self.assertFalse((target / "st-image-cinematic-poster").exists())

    def test_install_cover_designer_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "skills"
            result = self.run_installer(target, "--skill", "st-image-versatile-cover-designer")
            self.assertEqual(result.returncode, 0, result.stderr)
            skill = target / "st-image-versatile-cover-designer"
            self.assertTrue((skill / "agents/openai.yaml").is_file())
            self.assertTrue((skill / "references/style-catalog.md").is_file())
            self.assertEqual(len(list((skill / "assets/previews").glob("*.png"))), 11)
            self.assertFalse((target / "st-image-cinematic-poster").exists())


if __name__ == "__main__":
    unittest.main()
