import json
import unittest
from fetch_original_examples import unpack_kobra, unpack_konva


def registry(paths):
    return json.dumps({"name": "command-menu", "css": {},
                       "files": [{"path": path, "content": "abc\n"} for path in paths]}).encode()


class OriginalTests(unittest.TestCase):
    def test_registry_paths_are_allowlisted(self):
        raw = registry(["components/ui/command-menu.tsx", "lib/command-filter.ts"])
        files = unpack_kobra(raw)
        self.assertEqual(files["kobra/registry.json"], raw)
        self.assertEqual(files["kobra/command-menu.tsx"], b"abc\n")
        for unsafe in ("../../secret", "lib/command-filter.ts "):
            with self.assertRaises(ValueError):
                unpack_kobra(registry([unsafe, "lib/command-filter.ts"]))

    def test_registry_needs_every_file_once(self):
        for paths in (["lib/command-filter.ts"], ["lib/command-filter.ts"] * 2):
            with self.assertRaises(ValueError):
                unpack_kobra(registry(paths))

    def test_extracts_all_konva_blocks_without_rewriting(self):
        raw = b"title\n```js live vanilla\n// A\n````\n```js live react\n// B\n```\n```js live vue\n// C\n```\n"
        files = unpack_konva(raw)
        self.assertEqual(files["konva/Basic_demo.mdx"], raw)
        self.assertEqual(files["konva/vanilla.js"], b"// A\n")
        self.assertEqual(files["konva/react.jsx"], b"// B\n")
        self.assertEqual(files["konva/App.vue"], b"// C\n")

    def test_rejects_missing_or_unclosed_konva_sources(self):
        for raw in (b"none", b"```js live vue\nalert(1)\n"):
            with self.assertRaises(ValueError):
                unpack_konva(raw)


if __name__ == "__main__":
    unittest.main()
