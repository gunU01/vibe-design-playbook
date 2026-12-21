#!/bin/sh
# Mac-only browser test. No app install, package download, or external request.
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d /tmp/vibe-approval.XXXXXX)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' INT TERM
swiftc -parse-as-library scripts/check_approval_fixture.swift -o "$tmp/approval-check"
"$tmp/approval-check" "$PWD/examples/fixtures/agent-approval/index.html"
