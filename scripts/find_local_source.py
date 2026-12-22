#!/usr/bin/env python3
"""Find a few local UI reference files without browsing or dumping a repository."""
import argparse
import os
from pathlib import Path
import re
import sys
from collections import Counter
import unicodedata

DEFAULT_ROOT = Path.home() / "dev/vibe-design-originals/library"
EXTENSIONS = {".tsx", ".ts", ".jsx", ".js", ".vue", ".svelte", ".py", ".css", ".scss", ".html"}
IGNORE_DIRS = {"node_modules", "dist", "build", "coverage", "vendor", "public", "assets", "generated"}
ALIASES = {
    "검색": ("search", "filter"), "명령": ("command", "palette"), "팔레트": ("palette",),
    "캘린더": ("calendar",), "달력": ("calendar",), "일정": ("event", "calendar"),
    "날짜": ("date", "day"), "시간표": ("agenda", "timegrid"), "겹침": ("overlap", "placement"),
    "다중": ("multi", "multiple"), "선택": ("select", "selection", "transformer"),
    "회전": ("rotate", "transform", "transformer"), "조절": ("resize", "transform", "transformer"),
    "드래그": ("drag",), "승인": ("approval", "decision"), "실패": ("error", "failure"),
    "차트": ("chart",), "막대": ("bar", "bars", "stacked"), "애니메이션": ("motion", "animate"),
    "전환": ("transition",), "숫자": ("number", "tween", "ticker"),
    "채팅": ("chat", "message", "conversation"), "키보드": ("keyboard", "focus", "keydown"),
}
CURATED = {
    "command-menu.tsx": ("command", "palette", "search", "keyboard", "nested", "focus"),
    "command-filter.ts": ("command", "search", "filter"),
    "konva-transformer": ("transformer", "canvas", "rotate", "drag", "resize", "multi", "select"),
}
MAX_LINES = 80
MAX_FILE_BYTES = 512 * 1024


def words(text):
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", unicodedata.normalize("NFKC", text))
    return re.findall(r"[^\W_]+", text.casefold())


def query_terms(text):
    tokens = words(text)
    out = []
    for term in tokens:
        group = ALIASES.get(term)
        if not group:
            # Light handling for attached Korean particles (e.g. 캘린더에서).
            group = next((v for k, v in ALIASES.items() if len(k) >= 2 and term.startswith(k)), None)
        group = group or (term,)
        if group not in out and len(term) >= 2:
            out.append(group)
    return out[:12]


def read_code(path):
    with path.open("rb") as stream:
        data = stream.read(MAX_FILE_BYTES + 1)
    if len(data) > MAX_FILE_BYTES or b"\x00" in data:
        raise ValueError("not a bounded text source")
    return data.decode("utf-8").splitlines()


def candidates(root, groups):
    found = []
    for base in ("curated", "repos"):
        folder = root / base
        if folder.is_symlink() or not folder.is_dir():
            continue
        for parent, dirs, files in os.walk(folder, followlinks=False):
            dirs[:] = [name for name in dirs if not name.startswith(".") and name not in IGNORE_DIRS]
            for name in files:
                if name.startswith(".") or name.endswith(".min.js") or name.endswith(".d.ts"):
                    continue
                path = Path(parent) / name
                if path.suffix.lower() not in EXTENSIONS or path.is_symlink():
                    continue
                rel = path.relative_to(root).as_posix()
                file_words, path_words = set(words(name)), set(words(rel))
                curated_tokens = set(token for key, values in CURATED.items()
                                     if key in rel for token in values)
                matches = sum(any(x in path_words or x in curated_tokens for x in g) for g in groups)
                if matches == 0:
                    continue
                exact = sum(any(x in file_words for x in g) for g in groups)
                curated = sum(any(x in curated_tokens for x in g) for g in groups)
                score = matches * 8 + exact * 6 + curated * 4
                if any(x in path_words for x in ("demo", "example", "preview")):
                    score += 4
                if any(x in path_words for x in ("test", "tests", "spec")):
                    score -= 3
                found.append((score, rel))
    return sorted(found, key=lambda entry: (-entry[0], len(entry[1]), entry[1]))


def demo_cards(root, groups, limit=2):
    """Hand-written cards for runnable demos, matched on title and keywords."""
    scored = []
    for path in sorted((root / "demos").glob("*.md")):
        if path.name == "README.md" or path.is_symlink():
            continue
        head = set(words(" ".join(read_code(path)[:3])))
        matches = sum(any(x in head for x in g) for g in groups)
        if matches:
            scored.append((-matches, path.relative_to(root).as_posix()))
    return [rel for _, rel in sorted(scored)[:limit]]


def local_path(root, name):
    if not name or Path(name).is_absolute() or ".." in Path(name).parts:
        raise ValueError("use a relative filename from search results")
    path = root / name
    safe = path.resolve(strict=True)
    card = path.parent == root / "demos" and path.suffix == ".md"
    if not safe.is_relative_to(root) or safe != path or not (card or path.suffix.lower() in EXTENSIONS):
        raise ValueError("not a regular source path inside the archive")
    if any(p.startswith(".") for p in path.relative_to(root).parts):
        raise ValueError("hidden files are not eligible")
    return safe


def spread(hits, limit):
    selected, count, seen = [], Counter(), set()
    for _, rel in hits:
        parts = rel.split("/")
        group = "/".join(parts[:3] if parts[:2] == ["curated", "kobra-free"] else parts[:2])
        if count[group] < 2 and rel not in seen:
            selected.append(rel)
            count[group] += 1
            seen.add(rel)
        if len(selected) >= limit:
            break
    return selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--query")
    modes.add_argument("--read", metavar="RELATIVE_PATH")
    parser.add_argument("--needle", help="literal text to center the bounded source excerpt on")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--lines", type=int, default=40)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    args = parser.parse_args()
    if not 1 <= args.limit <= 6 or not 1 <= args.lines <= MAX_LINES:
        parser.error("--limit must be 1..6 and --lines 1..80")
    try:
        root = args.root.expanduser().resolve(strict=True)
        if not root.is_dir() or not (root / "manifest.json").is_file():
            raise ValueError("local source archive not found; no web or install action was taken")
        if args.query:
            groups = query_terms(args.query)
            results = demo_cards(root, groups) + spread(candidates(root, groups), args.limit)
            results = results[:args.limit]
            if not results:
                print("No matching local source files.")
            for item in results:
                print(item)
        else:
            name = local_path(root, args.read)
            lines = read_code(name)
            start = 0
            if args.needle:
                needle = args.needle.casefold()
                matches = (i for i,line in enumerate(lines) if needle in line.casefold())
                first = next(matches,None)
                if first is None:
                    raise ValueError("literal not found")
                start = max(0, first - args.lines//3)
            for i,line in enumerate(lines[start:start+args.lines],start+1):
                line = "".join(c if c.isprintable() or c == "\t" else "?" for c in line)
                print(f"{i:>5}  {line[:240]}{'…' if len(line)>240 else ''}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
