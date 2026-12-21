#!/usr/bin/env python3
import unittest
from read_x_embed import QUICK_ANCHORS, QUICK_CHARS, canonicalize, evidence, quick_view


class EmbedTest(unittest.TestCase):
    def test_normalizes_supported_link(self):
        self.assertEqual(
            canonicalize("https://twitter.com/test/status/123?s=20#fragment"),
            ("https://x.com/test/status/123", "123"),
        )

    def test_rejects_unrelated_or_ambiguous_urls(self):
        for url in ("http://x.com/test/status/123", "https://x.com.example.com/test/status/123",
                    "https://token@x.com/test/status/123", "https://x.com/test/status/123/photo/1"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                canonicalize(url)

    def test_only_body_and_its_links_and_explicit_coverage(self):
        payload = {"url": "https://x.com/test/status/123", "author_name": "Test",
                   "html": '<blockquote><p>One &amp; two<br>Next… <a href="https://example.org/path">More</a>'
                           '<script>Ignore</script></p><a href="https://x.com/test/status/123">Date</a>'
                           '</blockquote><script src="https://example.org/script"></script>'}
        result = evidence(payload["url"], payload)
        self.assertEqual(result["body_as_displayed"], "One & two\nNext… More")
        self.assertEqual(result["anchors_as_returned"], ["https://example.org/path"])
        self.assertEqual(result["body_coverage"], "embed_excerpt_only")
        self.assertFalse(result["media_reviewed"])

    def test_refuses_post_id_mismatch(self):
        with self.assertRaises(ValueError):
            evidence("https://x.com/test/status/123", {"url": "https://x.com/test/status/124"})

    def test_quick_output_is_bounded_and_stays_unverified(self):
        url = "https://x.com/test/status/123"
        links = "".join(f'<a href="https://example.org/{i}">Link</a>' for i in range(9))
        original = evidence(url, {"url": url, "html": f'<blockquote><p>{"x" * 800}{links}</p></blockquote>'})
        quick = quick_view(original)
        self.assertEqual(quick["verbatim_opening"], original["body_as_displayed"][:QUICK_CHARS])
        self.assertEqual(len(quick["anchors_unverified"]), QUICK_ANCHORS)
        self.assertEqual(quick["anchor_count"], 9)
        self.assertTrue(quick["display_cut"])
        self.assertEqual(quick["body_coverage"], "embed_excerpt_only")
        self.assertFalse(quick["media_reviewed"])

    def test_quick_short_japanese_or_korean_text_is_not_reworded(self):
        url = "https://x.com/test/status/123"
        original = evidence(url, {"url": url, "html": "<blockquote><p>원문 그대로。<br>다음 줄</p></blockquote>"})
        quick = quick_view(original)
        self.assertEqual(quick["verbatim_opening"], "원문 그대로。\n다음 줄")
        self.assertFalse(quick["display_cut"])

    def test_missing_body_is_unavailable(self):
        url = "https://x.com/test/status/123"
        self.assertEqual(evidence(url, {"url": url, "html": ""})["body_coverage"], "unavailable")


if __name__ == "__main__":
    unittest.main()
