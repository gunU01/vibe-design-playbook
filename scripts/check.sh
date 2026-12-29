#!/bin/sh
# Same offline repository checks locally and in GitHub Actions.
set -eu
cd "$(dirname "$0")/.."
case "${1-}" in
  ''|--webkit) ;;
  *) printf '%s\n' 'usage: sh scripts/check.sh [--webkit]' >&2; exit 2 ;;
esac
if [ "$#" -gt 1 ]; then
  printf '%s\n' 'usage: sh scripts/check.sh [--webkit]' >&2
  exit 2
fi
if [ "${1-}" = --webkit ] && [ "$(uname -s)" != Darwin ]; then
  printf '%s\n' 'The WebKit fixture tests require macOS with swiftc.' >&2
  exit 2
fi
export PYTHONDONTWRITEBYTECODE=1
python3 scripts/check_docs.py
python3 scripts/test_route.py
python3 scripts/test_read_x_embed.py
python3 scripts/test_fetch_original_examples.py
python3 scripts/test_find_local_source.py
python3 scripts/test_explore.py
python3 scripts/test_install_explorer.py
node --test scripts/test_tuning.cjs
node --check examples/fixtures/purpose-first/fixture.js
if [ "${1-}" = --webkit ]; then
  sh scripts/check_approval_fixture.sh
  sh scripts/check_purpose_fixtures.sh
fi
