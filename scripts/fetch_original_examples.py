#!/usr/bin/env python3
"""Copy two public references to a private temporary directory; never install or run."""
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

KOBRA_URL = "https://kobra.systems/r/command-menu.json"
KONVA_URL = ("https://raw.githubusercontent.com/konvajs/site/"
             "0f363d58aec583ef13f6b0339d5660f75b7e32d4/content/docs/"
             "select_and_transform/01_Basic_demo.mdx")
EXPECTED = {
    "kobra": "758ecd8a5a280addbd1d48a8a640de201d5bc5cedbc2643519cca7a3fd8f1124",
    "konva": "6ecac38424e12eb9464c6db734bc6ea8c7bff85c3943095bb3b9d0f77a34285f",
}
MAX_BYTES = 512 * 1024
KOBRA_COMPONENTS = {
    "components/ui/command-menu.tsx": "kobra/command-menu.tsx",
    "lib/command-filter.ts": "kobra/command-filter.ts",
}
KONVA_FILES = {"vanilla": "vanilla.js", "react": "react.jsx", "vue": "App.vue"}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def download(url, expected):
    request = Request(url, headers={"User-Agent": "Vibe-Playbook legitimate source review"})
    with build_opener(NoRedirect()).open(request, timeout=12) as response:
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError(f"oversized response: {url}")
    if digest(data) != expected:
        raise ValueError(f"source differs from the reviewed snapshot: {url}")
    return data


def unpack_kobra(raw):
    registry = json.loads(raw)
    if registry.get("name") != "command-menu" or not isinstance(registry.get("css"), dict):
        raise ValueError("not the expected command-menu registry")
    files = {"kobra/registry.json": raw}
    seen = set()
    for item in registry["files"]:
        name, body = item["path"], item["content"]
        if name not in KOBRA_COMPONENTS or name in seen or not isinstance(body, str):
            raise ValueError("unexpected Kobra source file")
        seen.add(name)
        files[KOBRA_COMPONENTS[name]] = body.encode("utf-8")
    if seen != set(KOBRA_COMPONENTS):
        raise ValueError("registry is missing source files")
    return files


def unpack_konva(raw):
    lines = raw.decode("utf-8").splitlines(keepends=True)
    files = {"konva/Basic_demo.mdx": raw}
    for idx, line in enumerate(lines):
        match = re.fullmatch(r"`{3,}js live (vanilla|react|vue)", line.strip())
        if match is None:
            continue
        filename = "konva/" + KONVA_FILES[match.group(1)]
        if filename in files:
            raise ValueError("duplicate Konva block")
        block = []
        for body in lines[idx + 1:]:
            if re.fullmatch(r"`{3,}", body.strip()):
                break
            block.append(body)
        else:
            raise ValueError("unclosed Konva code block")
        files[filename] = "".join(block).encode("utf-8")
    if len(files) != 1 + len(KONVA_FILES):
        raise ValueError("documentation is missing a Konva version")
    return files


def fetch():
    kobra = download(KOBRA_URL, EXPECTED["kobra"])
    konva = download(KONVA_URL, EXPECTED["konva"])
    files = {**unpack_kobra(kobra), **unpack_konva(konva)}
    includes = {
        "sources": {"kobra": KOBRA_URL, "konva": KONVA_URL},
        "files": {name: digest(data) for name, data in files.items()},
        "notice": "Local review only; no grant to redistribute these upstream examples.",
    }
    files["origin.json"] = (json.dumps(includes, indent=2) + "\n").encode()
    # Use an OS temp root rather than a caller-selected directory or environment TMPDIR.
    checkout = Path(__file__).resolve().parents[1]
    temp_root = next((p for p in (Path("/tmp").resolve(), Path("/var/tmp").resolve())
                      if p.is_dir() and not p.is_relative_to(checkout)), None)
    if temp_root is None:
        raise ValueError("no independent temporary directory found")
    work = Path(tempfile.mkdtemp(prefix="vibe-originals-", dir=temp_root))
    for name, data in files.items():
        file = work / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data)
    return work


if __name__ == "__main__":
    if len(sys.argv) != 1:
        sys.exit("usage: python3 scripts/fetch_original_examples.py")
    try:
        print(fetch())
    except (OSError, URLError, ValueError, KeyError, TypeError, AttributeError) as error:
        sys.exit(f"Could not obtain verified originals: {error}")
