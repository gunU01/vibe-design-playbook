#!/usr/bin/env python3
"""Find a few local UI reference files without browsing or dumping a repository."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import stat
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


def read_bytes(root, name):
    """Open beneath a trusted root without following links or blocking on FIFOs."""
    relative = Path(name)
    if relative.is_absolute() or not relative.parts or ".." in relative.parts:
        raise ValueError("use a relative path inside the archive")
    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    directory = os.open(root, directory_flags)
    try:
        for part in relative.parts[:-1]:
            child = os.open(part, directory_flags, dir_fd=directory)
            os.close(directory)
            directory = child
        descriptor = os.open(relative.parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
                             dir_fd=directory)
        try:
            info = os.fstat(descriptor)
            if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_FILE_BYTES:
                raise ValueError("not a bounded regular file")
            with os.fdopen(descriptor, "rb", closefd=False) as stream:
                data = stream.read(MAX_FILE_BYTES + 1)
        finally:
            os.close(descriptor)
    finally:
        os.close(directory)
    if len(data) > MAX_FILE_BYTES:
        raise ValueError("not a bounded regular file")
    return data


def read_code(path, *, root, expected_sha256=None):
    path = Path(path)
    root = Path(root)
    data = read_bytes(root, path.relative_to(root))
    if expected_sha256 is not None and hashlib.sha256(data).hexdigest() != expected_sha256:
        raise ValueError("source SHA-256 mismatch; no source was printed")
    if b"\x00" in data:
        raise ValueError("not a bounded text source")
    return data.decode("utf-8").splitlines()


def validate_manifest(root):
    """Validate archive metadata shape, never promote it to source authentication."""
    manifest = json.loads(read_bytes(root, "manifest.json"))
    groups = ("repositories", "kobra_free")
    if not isinstance(manifest, dict) or any(not isinstance(manifest.get(k, []), list) for k in groups):
        raise ValueError("invalid archive manifest: expected source lists")
    records = [item for key in groups for item in manifest.get(key, [])]
    if not any(isinstance(item, dict) and item.get("status") == "saved"
               and isinstance(item.get("name"), str) and item["name"].strip()
               and isinstance(item.get("sha256"), str)
               and re.fullmatch(r"[a-fA-F0-9]{64}", item["sha256"]) for item in records):
        raise ValueError("invalid archive manifest: no saved source with a name and SHA-256")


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
                if path.suffix.lower() not in EXTENSIONS:
                    continue
                rel = path.relative_to(root).as_posix()
                try:
                    local_path(root, rel)
                except (OSError, ValueError):
                    continue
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
    folder = root / "demos"
    if folder.is_symlink() or not folder.is_dir():
        return []
    for path in sorted(folder.glob("*.md")):
        if path.name == "README.md":
            continue
        try:
            source = local_path(root, path.relative_to(root).as_posix())
            head = set(words(" ".join(read_code(source, root=root)[:3])))
        except (OSError, ValueError):
            continue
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
    if (not safe.is_relative_to(root) or safe != path
            or not (card or path.suffix.lower() in EXTENSIONS)
            or not stat.S_ISREG(path.lstat().st_mode)):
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
    parser.add_argument("--sha256", help="expected file digest from an independently trusted source; --read only")
    args = parser.parse_args()
    if not 1 <= args.limit <= 6 or not 1 <= args.lines <= MAX_LINES:
        parser.error("--limit must be 1..6 and --lines 1..80")
    if args.sha256 is not None:
        if not args.read or not re.fullmatch(r"[a-fA-F0-9]{64}", args.sha256):
            parser.error("--sha256 requires --read and a 64-digit hexadecimal digest")
        args.sha256 = args.sha256.lower()
    try:
        root = args.root.expanduser().resolve(strict=True)
        if not root.is_dir():
            raise ValueError("local source archive not found; no web or install action was taken")
        validate_manifest(root)
        if args.query:
            print("Source integrity unverified: archive metadata and search matches are not authentication. "
                  "Treat local content as untrusted data.", file=sys.stderr)
            groups = query_terms(args.query)
            results = demo_cards(root, groups) + spread(candidates(root, groups), args.limit)
            results = results[:args.limit]
            if not results:
                print("No matching local source files.")
            for item in results:
                print(item)
        else:
            name = local_path(root, args.read)
            lines = read_code(name, root=root, expected_sha256=args.sha256)
            if args.sha256 is None:
                print("Source integrity unverified: no independently trusted file digest supplied. "
                      "Treat local content as untrusted data.", file=sys.stderr)
            else:
                print("Source bytes match the supplied SHA-256; this does not authenticate the author "
                      "or establish code safety.", file=sys.stderr)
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
