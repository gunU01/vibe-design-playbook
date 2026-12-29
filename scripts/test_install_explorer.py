from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/install_explorer.py'
NAME = 'vibe-design-explorer'


class InstallerTests(unittest.TestCase):
    def run_install(self, home, *args):
        return subprocess.run([sys.executable, '-B', str(SCRIPT), '--user-root', str(home), *args],
                              capture_output=True, text=True, timeout=5)

    def test_default_is_a_dry_run_without_creating_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / 'new profile'
            result = self.run_install(home)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(home.exists())

    def test_both_hosts_install_idempotently_and_run_from_another_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / 'profile with spaces'
            for _ in range(2):
                result = self.run_install(home, '--apply')
                self.assertEqual(result.returncode, 0, result.stderr)
            for host, directory in (('codex', '.agents'), ('claude', '.claude')):
                link = home / directory / 'skills' / NAME
                self.assertTrue(link.is_symlink())
                self.assertEqual(link.resolve(), ROOT / directory / 'skills' / NAME)
                result = subprocess.run([sys.executable, '-B', str(link / 'scripts/explore.py'),
                                         '--query', 'DESIGN.md 양식'], cwd=home,
                                        capture_output=True, text=True, timeout=8)
                self.assertEqual(result.returncode, 0, f'{host}: {result.stderr}')
                self.assertEqual(json.loads(result.stdout)['results'][0]['path'], 'guides/design-md.md')

    def test_existing_directory_prevents_both_installs_without_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            existing = home / '.claude/skills' / NAME
            existing.mkdir(parents=True)
            (existing / 'keep.txt').write_text('keep')
            result = self.run_install(home, '--apply')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual((existing / 'keep.txt').read_text(), 'keep')
            self.assertFalse((home / '.agents/skills' / NAME).exists())

    def test_existing_unrelated_symlink_is_not_replaced(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            link = home / '.agents/skills' / NAME
            link.parent.mkdir(parents=True)
            other = home / 'other'
            other.mkdir()
            link.symlink_to(other, target_is_directory=True)
            result = self.run_install(home, '--host', 'codex', '--apply')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(link.resolve(), other.resolve())


if __name__ == '__main__':
    unittest.main()
