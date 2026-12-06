"""Check the published collection and its installed copies without model calls."""
from pathlib import Path
import json
import re
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / 'scripts' / 'install_skills.py'
UPDATE = ROOT / 'scripts' / 'update_skills.py'
SKILLS = runpy.run_path(str(INSTALL))['SKILLS']


def cli(script, *args):
    return subprocess.run([sys.executable, '-B', str(script), *args], check=True,
                          capture_output=True, text=True).stdout


class CollectionTests(unittest.TestCase):
    def test_languages_and_names(self):
        self.assertEqual(len(SKILLS), 7)
        english = cli(INSTALL, '--list')
        self.assertEqual(english, cli(INSTALL, '--list', '--lang', 'en'))
        armenian = cli(INSTALL, '--list', '--lang', 'hy')
        self.assertNotRegex(english, r'[\u0531-\u058f]')
        for text in [english, armenian]:
            self.assertEqual([line.split()[0] for line in text.splitlines()], list(SKILLS))
        self.assertTrue(all(re.search(r'[\u0531-\u058f]', line) for line in armenian.splitlines()))

    def test_install_and_sync_in_armenian(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'skills'
            args = ['--destination', str(dest), '--lang', 'hy']
            self.assertIn('Տեղադրվեց', cli(INSTALL, '--all', *args))
            self.assertEqual({p.name for p in dest.iterdir()}, set(SKILLS))
            self.assertIn('արդիական է', cli(UPDATE, '--local', *args))
            for name in SKILLS:
                directory = dest / name
                self.assertTrue(name.startswith('st-image-'))
                self.assertIn('name: ' + name + '\n', (directory / 'SKILL.md').read_text(encoding='utf-8'))
                self.assertIn('$' + name, (directory / 'agents/openai.yaml').read_text(encoding='utf-8'))
                self.assertTrue(any(p.read_bytes() == (ROOT / 'LICENSE').read_bytes()
                                    for p in directory.glob('LICENSE*')))
                self.check_links(directory)

    def check_links(self, root):
        for md in root.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
                if link.startswith(('http:', 'https:', '#', 'mailto:')):
                    continue
                target = (md.parent / link.split('#')[0]).resolve()
                self.assertTrue(root.resolve() in target.parents and target.is_file(),
                                f'{md}: {link}')

    def test_shared_license_on_fresh_update(self):
        notice = (ROOT / "LICENSE").read_bytes()
        self.assertFalse(list((ROOT / "skills").glob("*/LICENSE-ST-Image")))
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            cli(UPDATE, "--local", "--destination", str(dest))
            for name in SKILLS:
                copies = [p for p in (dest / name).glob("LICENSE*") if p.read_bytes() == notice]
                self.assertEqual(len(copies), 1, name)

    def test_checkout_references(self):
        self.check_links(ROOT)

    def test_language_coverage(self):
        for path in ROOT.rglob('*'):
            if '.git' in path.parts or '__pycache__' in path.parts or not path.is_file():
                continue
            self.assertNotRegex(str(path.relative_to(ROOT)), r'[\u3400-\u9fff]')
            if path.suffix in {'.md', '.py', '.json', '.yaml'}:
                self.assertNotRegex(path.read_text(encoding='utf-8'), r'[\u3400-\u9fff]', str(path))

    def test_numbered_styles_and_manifests(self):
        for name, file, count in [('cinematic-poster', 'layouts', 36),
                                  ('versatile-cover-designer', 'style-catalog', 99)]:
            path = ROOT / 'skills' / ('st-image-' + name) / 'references' / (file + '.md')
            ids = re.findall(r'^(\d+)\. ', path.read_text(encoding='utf-8'), re.M)
            self.assertEqual(list(map(int, ids)), list(range(1, count + 1)))
        for path in (ROOT / 'references').glob('*.md'):
            body = path.read_text(encoding='utf-8').split(chr(96) * 3 + 'json')[1].split(chr(96) * 3)[0]
            self.assertIsInstance(json.loads(body), dict)
