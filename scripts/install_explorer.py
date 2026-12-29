#!/usr/bin/env python3
"""Preview or install local skill links; never overwrite existing skills."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = 'vibe-design-explorer'
HOSTS = {'codex': '.agents', 'claude': '.claude'}


def install(user_root, hosts, apply=False):
    plan = []
    for host in hosts:
        source = ROOT / HOSTS[host] / 'skills' / NAME
        target = user_root / HOSTS[host] / 'skills' / NAME
        if not (source / 'SKILL.md').is_file():
            raise ValueError(f'missing skill source: {source}')
        if target.is_symlink() and target.resolve() == source:
            state = 'already installed'
        elif target.is_symlink() or target.exists():
            raise ValueError(f'existing skill left untouched: {target}')
        else:
            state = 'link'
        plan.append((source, target, state))
    # Preflight all hosts before changing either location.
    created = []
    try:
        for source, target, state in plan:
            if apply and state == 'link':
                target.parent.mkdir(parents=True, exist_ok=True)
                target.symlink_to(source, target_is_directory=True)
                created.append(target)
    except OSError:
        for target in reversed(created):
            target.unlink()
        raise
    for source, target, state in plan:
        print(f'{state}: {target} -> {source}')
    if not apply:
        print('Preview only; use --apply to create these skill links.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', choices=('codex', 'claude', 'both'), default='both')
    parser.add_argument('--user-root', type=Path, default=Path.home(), help='user profile directory; defaults to your home')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        hosts = tuple(HOSTS) if args.host == 'both' else (args.host,)
        install(args.user_root.expanduser().absolute(), hosts, args.apply)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Skill installation stopped: {error}\n')


if __name__ == '__main__':
    main()
