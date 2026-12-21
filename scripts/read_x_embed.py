#!/usr/bin/env python3
"""Read the official public X embed as explicitly incomplete source evidence."""
import argparse
from datetime import datetime, timezone
from html.parser import HTMLParser
import json
import re
import sys
from urllib.error import URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, build_opener, Request

EMBED = "https://publish.x.com/oembed"
HOSTS = {"x.com", "www.x.com", "twitter.com", "www.twitter.com", "mobile.twitter.com"}
LIMIT = 256 * 1024


def canonicalize(value):
    u = urlsplit(value.strip())
    path = re.fullmatch(r"/([A-Za-z0-9_]{1,15})/status/([0-9]{1,20})/?", u.path)
    if u.scheme != "https" or u.netloc.lower() not in HOSTS or not path:
        raise ValueError("expected a public https://x.com/account/status/ID URL")
    account, post_id = path.groups()
    return f"https://x.com/{account}/status/{post_id}", post_id


class Body(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.links = [], []
        self.quote = self.paragraph = self.ignored = 0

    def handle_starttag(self, tag, attrs):
        if tag == "blockquote":
            self.quote += 1
        if not self.quote:
            return
        if tag == "p":
            if self.parts:
                self.parts.append("\n\n")
            self.paragraph += 1
        if self.paragraph:
            if tag in {"script", "style"}:
                self.ignored += 1
            elif tag == "br":
                self.parts.append("\n")
            elif tag == "a" and not self.ignored:
                href = dict(attrs).get("href") or ""
                parsed = urlsplit(href)
                if parsed.scheme == "https" and parsed.netloc and href not in self.links:
                    self.links.append(href)

    def handle_endtag(self, tag):
        if tag in {"script", "style"} and self.ignored:
            self.ignored -= 1
        if tag == "p" and self.paragraph:
            self.paragraph -= 1
        if tag == "blockquote" and self.quote:
            self.quote -= 1

    def handle_data(self, value):
        if self.quote and self.paragraph and not self.ignored:
            self.parts.append(value)


def evidence(input_url, payload):
    canonical, expected_id = canonicalize(input_url)
    observed, returned_id = canonicalize(payload["url"])
    if expected_id != returned_id:
        raise ValueError("embed identifies a different post")
    parser = Body()
    parser.feed(payload["html"])
    body = "".join(parser.parts).strip()
    return {
        "requested_url": canonical,
        "observed_url": observed,
        "post_id": returned_id,
        "author": payload.get("author_name"),
        "author_url": payload.get("author_url"),
        "read_path": "official_x_oembed",
        "body_coverage": "embed_excerpt_only" if body else "unavailable",
        "body_as_displayed": body,
        "anchors_as_returned": parser.links,
        "media_reviewed": False,
        "thread_reviewed": False,
        "destinations_reviewed": False,
    }


QUICK_CHARS = 640
QUICK_ANCHORS = 6


def quick_view(record):
    """Bound the display without reclassifying the source, or opening its links."""
    body = record["body_as_displayed"]
    links = record["anchors_as_returned"]
    # Control characters can hide or alter terminal output. Full mode keeps original wording.
    preview = "".join(ch for ch in body[:QUICK_CHARS] if ch.isprintable() or ch in "\n\t")
    return {
        "post_id": record["post_id"],
        "body_coverage": record["body_coverage"],
        "verbatim_opening": preview,
        "display_cut": len(body) > QUICK_CHARS,
        "anchors_unverified": [href for href in links[:QUICK_ANCHORS] if len(href) <= 360],
        "anchor_count": len(links),
        "media_reviewed": False,
    }


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--quick", action="store_true", help="show only a bounded opening and unverified anchors")
    args = parser.parse_args()
    try:
        canonical, _ = canonicalize(args.url)
        request = Request(EMBED + "?" + urlencode({
            "url": canonical.replace("https://x.com/", "https://twitter.com/", 1),
            "omit_script": "true", "hide_thread": "true",
        }), headers={"Accept": "application/json"})
        with build_opener(NoRedirect()).open(request, timeout=10) as response:
            raw = response.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise ValueError("embed response exceeds size limit")
        result = evidence(canonical, json.loads(raw))
        result["observed_at_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    except (URLError, OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"X embed unavailable or unverified: {error}", file=sys.stderr)
        return 1
    if args.quick:
        print(json.dumps(quick_view(result), ensure_ascii=False, separators=(",", ":")))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
