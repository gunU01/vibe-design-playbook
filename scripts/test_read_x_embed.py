#!/usr/bin/env python3
import unittest
from read_x_embed import canonicalize, evidence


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

    def test_missing_body_is_unavailable(self):
        url = "https://x.com/test/status/123"
        self.assertEqual(evidence(url, {"url": url, "html": ""})["body_coverage"], "unavailable")


if __name__ == "__main__":
    unittest.main()
