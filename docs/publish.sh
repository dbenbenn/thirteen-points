#!/usr/bin/env bash
# publish.sh "commit message": test the page, and only if every check passes commit, push and wait until it is live
cd "$(dirname "$0")/.."; set -euo pipefail
if [ -z "${PLAYWRIGHT_BROWSERS_PATH:-}" ]; then eval "$(systemctl --user show-environment | grep ^PLAYWRIGHT | sed 's/^/export /')"; fi
python3 docs/test.py
git add docs && git commit -qm "$1" && git push -q
until curl -s https://dbenbenn.github.io/thirteen-points/ | cmp -s - docs/index.html; do sleep 8; done; echo live
