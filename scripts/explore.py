#!/usr/bin/env python3
"""Bounded, offline discovery and reading of the playbook's Markdown resources."""
import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata

sys.dont_write_bytecode = True
from find_local_source import read_bytes
from route import TOPICS, matches

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = {
    'entry': ('README.md', 'AGENTS.md', 'llms.txt'),
    'prompt': ('prompts/[0-9][0-9]-*.md',),
    'guide': ('guides/*.md',),
    'resource': ('resources/*.md',),
    'example': ('examples/code/[0-9][0-9]-*.md', 'examples/fixtures/*/README.md',
                'examples/originals/README.md', 'examples/landing-page.md', 'examples/brief-template.md'),
    'reference': ('third-party/README.md', 'third-party/*/*.md'),
}
CUES = {
    'guides/user-journey.md': ('사용자 여정', '여정 지도', 'user journey', '회원가입 흐름', '페르소나', 'persona'),
    'guides/design-md.md': ('design.md', '디자인 규칙', '디자인 양식'),
    'guides/agent-skills.md': ('스킬', 'skill', '설치', 'install', 'claude', 'codex'),
    'guides/source-intake.md': ('링크 수집', '원문', 'source intake'),
    'guides/reference-safety.md': ('출처 검증', '보안', '안전', 'security', 'provenance'),
    'guides/from-link-to-design.md': ('전체 개선', '전체 흐름', 'purpose first'),
    'guides/checklist.md': ('체크리스트', 'checklist', '완료 확인'),
    'guides/anti-patterns.md': ('안티패턴', '촌스러운', 'anti-pattern'),
    'resources/animation-repos.md': ('애니메이션 라이브러리', 'animation library', '모션 라이브러리'),
    'resources/component-libraries.md': ('컴포넌트 라이브러리', 'component library'),
    'resources/sites.md': ('참고 사이트', 'reference sites'),
}


def normalized(text):
    return unicodedata.normalize('NFKC', text).casefold()


def documents(root):
    out = []
    for kind, patterns in PATTERNS.items():
        for pattern in patterns:
            for file in sorted(root.glob(pattern)):
                if file.is_symlink():
                    continue
                rel = file.relative_to(root).as_posix()
                try:
                    body = read_bytes(root, rel).decode('utf-8')
                except (OSError, ValueError):
                    continue
                heading = re.search(r'^#\s+(.+)$', body, re.MULTILINE)
                out.append({'path': rel, 'kind': kind, 'title': heading[1] if heading else file.name,
                            'body': body})
    return out


def public(item):
    return {key: item[key] for key in ('path', 'kind', 'title')}


def search(items, query):
    query = ' '.join(normalized(query).split())
    terms = set(re.findall(r'[^\W_]+', query))
    topics = {ident: sum(matches(term, query) for term in aliases)
              for ident, aliases in TOPICS.items()}
    if '폼' in terms:
        topics['12'] = max(1, topics['12'])
    want_example = any(cue in query for cue in ('예제', '코드', 'example', 'snippet'))
    found = []
    for item in items:
        title = normalized(item['title'] + ' ' + item['path'])
        body = normalized(item['body'])
        score = sum(5 * (term in title) + (term in body) for term in terms if len(term) > 1)
        score += 80 * sum(matches(cue, query) for cue in CUES.get(item['path'], ()))
        ident = Path(item['path']).name[:2]
        if item['kind'] in ('prompt', 'example') and topics.get(ident):
            score += 60 * topics[ident]
            if item['kind'] == 'example' and want_example:
                score += 30
            elif item['kind'] == 'prompt':
                score += 5
        if score:
            found.append((score, item))
    return [item for _, item in sorted(found, key=lambda pair: (-pair[0], pair[1]['path']))]


def excerpt(root, path, items, section, start, count, budget):
    if path not in {item['path'] for item in items}:
        raise ValueError('not an indexed playbook document; use --query or --list')
    lines = read_bytes(root, path).decode('utf-8').splitlines()
    begin, end = 0, len(lines)
    if section:
        headings, fence = [], None
        for i, line in enumerate(lines):
            marker = re.match(r'^\s{0,3}(`{3,}|~{3,})(.*)$', line)
            if marker:
                run, tail = marker.groups()
                if fence is None:
                    fence = run
                elif run[0] == fence[0] and len(run) >= len(fence) and not tail.strip():
                    fence = None
                continue
            if fence is None and (heading := re.match(r'^(#{1,6})\s+(.+?)\s*$', line)):
                headings.append((i, len(heading[1]), heading[2]))
        selected = [(i, depth) for i, depth, title in headings if normalized(title) == normalized(section)]
        if len(selected) != 1:
            raise ValueError('section missing or ambiguous; use --read without --section')
        begin, depth = selected[0]
        end = next((i for i, level, _ in headings if i > begin and level <= depth), len(lines))
    begin = max(begin, start - 1)
    if begin >= end:
        raise ValueError('start line is outside the selected document or section')
    stop = min(end, begin + count)
    text = '\n'.join(lines[begin:stop])
    content = text[:budget]
    shown = stop - begin if len(text) <= budget else len(content.splitlines())
    return {'path': path, 'start_line': begin + 1, 'end_line': begin + shown,
            'content': content, 'truncated': stop < end or len(text) > budget,
            'partial_line': len(text) > budget and content[-1:] != '\n'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--query')
    action.add_argument('--list', action='store_true')
    action.add_argument('--read')
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--kind', choices=tuple(PATTERNS))
    parser.add_argument('--limit', type=int, default=5)
    parser.add_argument('--section')
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--lines', type=int, default=60)
    parser.add_argument('--max-chars', type=int, default=6000)
    args = parser.parse_args()
    if not (1 <= args.limit <= 12 and 1 <= args.lines <= 120 and args.start >= 1
            and 256 <= args.max_chars <= 12000):
        parser.error('limit must be 1..12, lines 1..120, start positive and max-chars 256..12000')
    try:
        root = args.root.expanduser().resolve(strict=True)
        if args.query is not None and (not args.query.strip() or len(args.query) > 1000):
            raise ValueError('query must be 1..1000 characters')
        items = documents(root)
        result = {'repository_root': str(root), 'mode': 'analyze'}
        if args.read:
            result.update(excerpt(root, args.read, items, args.section, args.start, args.lines, args.max_chars))
        else:
            if args.kind:
                items = [item for item in items if item['kind'] == args.kind]
            found = search(items, args.query) if args.query is not None else items
            result.update(total=len(found), truncated=len(found) > args.limit,
                          results=[public(item) for item in found[:args.limit]])
        print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
    except (OSError, ValueError) as error:
        parser.exit(1, f'Playbook exploration failed: {error}\n')


if __name__ == '__main__':
    main()
