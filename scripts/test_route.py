"""Tests for offline routing and the read-only default."""
import json
import unittest

import route


class RouterTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((route.ROOT / "prompts/catalog.json").read_text(encoding="utf-8"))

    def test_catalog_ids_and_artifacts_match(self):
        self.assertEqual(set(route.TOPICS), {entry["id"] for entry in self.catalog})
        for entry in self.catalog:
            self.assertTrue((route.ROOT / entry["path"]).is_file())

    def test_korean_accessibility_is_read_only_by_default(self):
        item, alternatives = route.choose(self.catalog, "한국어 모바일 키보드 접근성 점검")
        result = route.route(item, "analyze", alternatives)
        self.assertEqual((result["id"], result["prompt_mode"], result["mode"]), ("21", "change", "analyze"))

    def test_specific_tool_and_edit(self):
        item, alternatives = route.choose(self.catalog, "MotionSites Studio 적용")
        result = route.route(item, "change", alternatives)
        self.assertEqual((result["id"], result["mode"]), ("26", "change"))

    def test_tied_or_unknown_intent_gets_read_only_audit(self):
        item, alternatives = route.choose(self.catalog, "mobile shadow")
        self.assertEqual(item["id"], "02")
        self.assertEqual(len(alternatives), 2)
        self.assertEqual(route.route(item, "change", alternatives)["mode"], "analyze")
        item, alternatives = route.choose(self.catalog, "???")
        self.assertEqual(route.route(item, "change", alternatives)["mode"], "analyze")


if __name__ == "__main__":
    unittest.main()
