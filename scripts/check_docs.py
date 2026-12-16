#!/usr/bin/env python3
"""Check local Markdown links, fences, and the prompt catalog. No network access."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import collections
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
markdown = sorted(ROOT.rglob('*.md'))

def headings(path):
    anchors = set()
    seen = collections.Counter()
    in_fence = False
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('```'):
            in_fence = not in_fence
        if in_fence or not line.startswith('#'):
            continue
        text = re.sub(r'^#+\s+', '', line).strip().lower()
        slug = re.sub(r'[^\w\-\s]', '', text).replace(' ', '-')
        count = seen[slug]
        seen[slug] += 1
        anchors.add(slug if count == 0 else f'{slug}-{count}')
    return anchors

for doc in markdown:
    body = doc.read_text(encoding='utf-8')
    if sum(line.startswith('```') for line in body.splitlines()) % 2:
        errors.append(f'{doc.relative_to(ROOT)}: unbalanced code fences')
    for target in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', body):
        parts = urlsplit(target)
        if parts.scheme or parts.netloc:
            continue
        path = (doc.parent / unquote(parts.path)).resolve() if parts.path else doc
        if not path.is_relative_to(ROOT):
            errors.append(f'{doc.relative_to(ROOT)}: link escapes repository: {target}')
        elif not path.exists():
            errors.append(f'{doc.relative_to(ROOT)}: missing link: {target}')
        elif parts.fragment and path.suffix == '.md' and unquote(parts.fragment) not in headings(path):
            errors.append(f'{doc.relative_to(ROOT)}: missing anchor: {target}')

catalog = json.loads((ROOT / 'prompts/catalog.json').read_text(encoding='utf-8'))
paths = [item['path'] for item in catalog]
ids = [item['id'] for item in catalog]
if len(set(paths)) != len(paths) or len(set(ids)) != len(ids):
    errors.append('Duplicate prompt path or ID')
actual = {str(p.relative_to(ROOT)) for p in (ROOT / 'prompts').glob('[0-9][0-9]-*.md')}
if set(paths) != actual:
    errors.append('Prompt catalog and files differ')
index = (ROOT / 'prompts/README.md').read_text(encoding='utf-8')
agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
for item in catalog:
    path = ROOT / item['path']
    if not path.is_file():
        errors.append(f'Missing prompt: {item["path"]}')
        continue
    body = path.read_text(encoding='utf-8')
    if f'](../examples/code/{path.name})' not in body:
        errors.append(f'Prompt missing example link: {item["path"]}')
    if not body.startswith(f'# {item["id"]}. {item["title"]}\n'):
        errors.append(f'Prompt title differs: {item["path"]}')
    for required in ('{{', 'Done when:', 'Common rules:', '```text'):
        if required not in body:
            errors.append(f'Prompt missing {required}: {item["path"]}')
    if item.get('mode') not in ('analyze', 'change'):
        errors.append(f'Bad mode in catalog: {item["path"]}')
    fields = [line.split(':', 1)[0] for line in body.splitlines() if '{{' in line and ':' in line.split('{{')[0]]
    if item.get('inputs') != fields:
        errors.append(f'Catalog inputs differ: {item["path"]}')
    if f']({item["path"]}) | {item.get("mode")} |' not in agents:
        errors.append(f'Prompt missing from AGENTS.md or mode differs: {item["path"]}')
    if f']({path.name})' not in index:
        errors.append(f'Prompt missing from index: {item["path"]}')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f'PASS: {len(markdown)} Markdown files, {len(catalog)} prompts; local links, anchors, fences and catalog')
