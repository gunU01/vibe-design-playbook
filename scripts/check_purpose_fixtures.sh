#!/bin/sh
# Offline macOS WebKit interaction checks for the purpose-first comparisons.
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d /tmp/vibe-purpose.XXXXXX)
trap 'rm -rf "$tmp"' EXIT
if [ "$#" -gt 1 ]; then echo "usage: $0 [absolute screenshot directory]" >&2; exit 2; fi
if [ "$#" -eq 1 ]; then
  case "$1" in /*) mkdir -p "$1";; *) echo "use an absolute screenshot directory" >&2; exit 2;; esac
fi
swiftc -parse-as-library scripts/check_purpose_fixtures.swift -o "$tmp/check"
"$tmp/check" "$PWD/examples/fixtures/purpose-first/index.html" "$@"
