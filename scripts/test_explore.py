from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/explore.py'


class ExplorerTests(unittest.TestCase):
    def run_cli(self, *args, cwd=None):
        return subprocess.run([sys.executable, '-B', str(SCRIPT), *args], cwd=cwd,
                              capture_output=True, text=True, timeout=8)

    def result(self, *args):
        result = self.run_cli(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_korean_accessibility_finds_prompt_without_entering_change_mode(self):
        result = self.result('--query', '모바일 키보드 접근성 점검')
        self.assertEqual(result['mode'], 'analyze')
        self.assertIn('prompts/21-accessibility.md', [x['path'] for x in result['results']])
        self.assertLessEqual(len(result['results']), 5)

    def test_design_template_query_finds_the_guide(self):
        result = self.result('--query', 'DESIGN.md 양식')
        self.assertEqual(result['results'][0]['path'], 'guides/design-md.md')

    def test_form_code_query_surfaces_a_code_example(self):
        result = self.result('--query', '폼 코드 예제')
        self.assertIn('examples/code/12-forms.md', [x['path'] for x in result['results']])

    def test_unknown_topic_does_not_invent_a_relevant_match(self):
        result = self.result('--query', 'qzvxnonexistentkeyword')
        self.assertEqual(result['results'], [])

    def test_list_can_be_limited_to_guides(self):
        result = self.result('--list', '--kind', 'guide', '--limit', '3')
        self.assertEqual(len(result['results']), 3)
        self.assertTrue(all(x['kind'] == 'guide' for x in result['results']))
        self.assertGreater(result['total'], 3)

    def test_read_is_bounded_and_includes_source_lines(self):
        result = self.result('--read', 'AGENTS.md', '--lines', '2')
        self.assertEqual(result['path'], 'AGENTS.md')
        self.assertEqual(result['start_line'], 1)
        self.assertEqual(result['end_line'], 2)
        self.assertTrue(result['truncated'])
        self.assertIn('# Agent guide', result['content'])

    def test_section_read_stops_at_the_next_same_level_heading(self):
        result = self.result('--read', 'AGENTS.md', '--section', 'Other material')
        self.assertIn('Local first', result['content'])
        self.assertNotIn('## Editing this repository', result['content'])
        missing = self.run_cli('--read', 'AGENTS.md', '--section', 'No such section')
        self.assertNotEqual(missing.returncode, 0)
        self.assertEqual(missing.stdout, '')

    def test_code_fence_headings_are_not_document_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / 'guides').mkdir()
            (root / 'guides/sample.md').write_text('# Guide\n## Real\n```md\n## Fake\n```\n## Next\n')
            result = self.run_cli('--root', str(root), '--read', 'guides/sample.md', '--section', 'Fake')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')

    def test_paths_and_executable_files_are_not_readable(self):
        for path in ('../outside.md', '/etc/passwd', 'scripts/route.py'):
            with self.subTest(path=path):
                result = self.run_cli('--read', path)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, '')

    def test_symlinked_guide_is_not_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / 'guides').mkdir()
            (root / 'outside.md').write_text('outside fixture')
            (root / 'guides/link.md').symlink_to(root / 'outside.md')
            result = self.run_cli('--root', str(root), '--read', 'guides/link.md')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, '')

    def test_unrelated_cwd_and_query_text_do_not_change_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            result = self.run_cli('--query', '$(touch marker) 접근성', cwd=directory)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(list(directory.iterdir()), [])

    def test_large_document_excerpt_stays_within_output_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / 'guides').mkdir()
            (root / 'guides/long.md').write_text('# Long\n' + 'x' * 10000)
            result = self.result('--root', str(root), '--read', 'guides/long.md')
            self.assertLessEqual(len(result['content']), 6000)
            self.assertTrue(result['truncated'])


if __name__ == '__main__':
    unittest.main()
