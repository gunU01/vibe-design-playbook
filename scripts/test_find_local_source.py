from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

from find_local_source import candidates, demo_cards, local_path, query_terms, read_code, spread

SCRIPT = Path(__file__).with_name('find_local_source.py')


class LocalSourceTests(unittest.TestCase):
    def fixture(self, root, rel, source="export const Search = 1;\n"):
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(source)
        return f

    def manifest(self, root):
        (root / 'manifest.json').write_text(json.dumps({
            'repositories': [{'name': 'fixture/source', 'status': 'saved',
                              'oid': '1' * 40, 'directory': 'repos/project',
                              'sha256': '2' * 64}],
            'kobra_free': [],
        }))

    def cli(self, root, *args):
        try:
            return subprocess.run([sys.executable, '-B', str(SCRIPT), '--root', str(root), *args],
                                  text=True, capture_output=True, timeout=3)
        except subprocess.TimeoutExpired:
            self.fail('source reader blocked on a special file')

    def test_searches_korean_topics_and_limits_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.fixture(root, 'curated/kobra-free/command-menu/command-menu.tsx')
            self.fixture(root, 'repos/project/src/calendar.tsx')
            self.fixture(root, 'repos/project/dist/big-command.js')
            out = spread(candidates(root, query_terms('명령 검색')), 4)
            self.assertEqual(out, ['curated/kobra-free/command-menu/command-menu.tsx'])
            self.assertIn('repos/project/src/calendar.tsx',
                          spread(candidates(root, query_terms('캘린더에서')), 4))

    def test_cannot_read_unrelated_paths_or_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            p = self.fixture(root, 'repos/project/src/calendar.tsx')
            self.assertEqual(read_code(local_path(root, 'repos/project/src/calendar.tsx'), root=root),
                             ['export const Search = 1;'])
            (root / 'link.tsx').symlink_to(p)
            for name in ('../other.ts', 'link.tsx', str(p)):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    local_path(root, name)

    def test_demo_search_does_not_follow_symlinked_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            root, outside = base / 'archive', base / 'outside'
            root.mkdir()
            self.fixture(outside, 'command.md', '# Command search\nOutside the archive\n')
            (root / 'demos').symlink_to(outside, target_is_directory=True)
            self.assertEqual(demo_cards(root, query_terms('command search')), [])

    def test_demo_search_skips_file_symlinks_and_keeps_regular_cards(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            card = self.fixture(root, 'demos/command.md', '# Command search\nRegular card\n')
            (root / 'demos/link.md').symlink_to(card)
            self.assertEqual(demo_cards(root, query_terms('command search')), ['demos/command.md'])

    def test_special_files_are_not_valid_source_paths_or_search_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            fifo = root / 'repos/project/command.tsx'
            fifo.parent.mkdir(parents=True)
            os.mkfifo(fifo)
            with self.assertRaises(ValueError):
                local_path(root, 'repos/project/command.tsx')
            self.assertEqual(candidates(root, query_terms('command')), [])

    def test_cli_rejects_fifo_without_waiting_for_writer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.manifest(root)
            fifo = root / 'repos/project/command.tsx'
            fifo.parent.mkdir(parents=True)
            os.mkfifo(fifo)
            result = self.cli(root, '--read', 'repos/project/command.tsx')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')

    def test_demo_search_skips_fifo_without_waiting_for_writer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.manifest(root)
            (root / 'demos').mkdir()
            os.mkfifo(root / 'demos/command.md')
            result = self.cli(root, '--query', 'command')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), 'No matching local source files.')

    def test_reader_rejects_file_replaced_by_symlink_after_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            file = self.fixture(root, 'repos/project/command.tsx', 'original\n')
            outside = self.fixture(root, 'outside.tsx', 'replaced\n')
            checked = local_path(root, 'repos/project/command.tsx')
            file.unlink()
            file.symlink_to(outside)
            with self.assertRaises((OSError, ValueError)):
                read_code(checked, root=root)

    def test_reader_rejects_parent_replaced_by_symlink_after_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            root = base / 'archive'
            checked = self.fixture(root, 'repos/project/command.tsx', 'original\n')
            local_path(root, 'repos/project/command.tsx')
            outside = base / 'outside'
            self.fixture(outside, 'project/command.tsx', 'outside archive\n')
            (root / 'repos').rename(root / 'original-repos')
            (root / 'repos').symlink_to(outside, target_is_directory=True)
            with self.assertRaises((OSError, ValueError)):
                read_code(checked, root=root)

    def test_cli_rejects_empty_malformed_or_wrong_shape_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.fixture(root, 'repos/project/command.tsx')
            for raw in ('{}', 'null', '{', '{"repositories":"wrong"}',
                        '{"repositories":[{"name":"fixture"}]}'):
                with self.subTest(raw=raw):
                    (root / 'manifest.json').write_text(raw)
                    result = self.cli(root, '--query', 'command')
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, '')

    def test_cli_does_not_follow_manifest_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            root = base / 'archive'
            root.mkdir()
            self.manifest(base)
            (root / 'manifest.json').symlink_to(base / 'manifest.json')
            result = self.cli(root, '--query', 'command')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')

    def test_cli_rejects_manifest_fifo_without_waiting(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            os.mkfifo(root / 'manifest.json')
            result = self.cli(root, '--query', 'command')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')

    def test_unpinned_search_and_read_are_explicitly_unverified(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.manifest(root)
            self.fixture(root, 'repos/project/command.tsx', 'original\n')
            for args in (('--query', 'command'), ('--read', 'repos/project/command.tsx')):
                with self.subTest(args=args):
                    result = self.cli(root, *args)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn('unverified', result.stderr.lower())
            self.fixture(root, 'repos/project/command.tsx', 'changed\n')
            result = self.cli(root, '--read', 'repos/project/command.tsx')
            self.assertIn('changed', result.stdout)
            self.assertIn('unverified', result.stderr.lower())

    def test_pinned_read_checks_the_bytes_before_printing_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.manifest(root)
            self.fixture(root, 'repos/project/command.tsx', 'original\n')
            expected = hashlib.sha256(b'original\n').hexdigest()
            result = self.cli(root, '--read', 'repos/project/command.tsx', '--sha256', expected)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('original', result.stdout)
            self.fixture(root, 'repos/project/command.tsx', 'tampered\n')
            result = self.cli(root, '--read', 'repos/project/command.tsx', '--sha256', expected)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')
            self.assertIn('mismatch', result.stderr.lower())

    def test_pin_is_not_accepted_for_search_or_as_an_invalid_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.manifest(root)
            for args in (('--query', 'command', '--sha256', 'a' * 64),
                         ('--read', 'repos/project/command.tsx', '--sha256', 'not-a-digest')):
                with self.subTest(args=args):
                    result = self.cli(root, *args)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, '')

    def test_reader_keeps_text_and_size_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for body in ('a\x00b', 'x' * (512 * 1024 + 1)):
                with self.subTest(size=len(body)):
                    file = self.fixture(root, 'repos/project/command.tsx', body)
                    with self.assertRaises(ValueError):
                        read_code(file, root=root)


if __name__ == '__main__':
    unittest.main()
