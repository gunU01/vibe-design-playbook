from pathlib import Path
import tempfile
import unittest
from find_local_source import candidates, local_path, query_terms, read_code, spread


class LocalSourceTests(unittest.TestCase):
    def fixture(self, root, rel, source="export const Search = 1;\n"):
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(source)
        return f

    def test_searches_korean_topics_and_limits_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            self.fixture(root, "curated/kobra-free/command-menu/command-menu.tsx")
            self.fixture(root, "repos/project/src/calendar.tsx")
            self.fixture(root, "repos/project/dist/big-command.js")
            out = spread(candidates(root, query_terms("명령 검색")), 4)
            self.assertEqual(out, ["curated/kobra-free/command-menu/command-menu.tsx"])
            self.assertIn("repos/project/src/calendar.tsx",
                          spread(candidates(root, query_terms("캘린더에서")), 4))

    def test_cannot_read_unrelated_paths_or_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            p = self.fixture(root, "repos/project/src/calendar.tsx")
            self.assertEqual(read_code(local_path(root, "repos/project/src/calendar.tsx")), ["export const Search = 1;"])
            (root / "link.tsx").symlink_to(p)
            for name in ("../other.ts", "link.tsx", str(p)):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    local_path(root, name)


if __name__ == "__main__":
    unittest.main()
