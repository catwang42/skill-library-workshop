#!/usr/bin/env bash
# Banned-terms scan. Exit 0 = clean, 1 = findings.
# Runs as a Claude Code hook (see .claude/settings.json), a git pre-commit
# hook, and a CI step. Terms live in reference/banned-terms.txt.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
TERMS_FILE="$ROOT/reference/banned-terms.txt"
[ -f "$TERMS_FILE" ] || { echo "missing $TERMS_FILE"; exit 1; }

# Scan tracked content, excluding the guardrail machinery itself.
PATTERN="$(grep -v '^\s*#' "$TERMS_FILE" | grep -v '^\s*$' | paste -sd'|' -)"
HITS="$(grep -rniE "$PATTERN" "$ROOT" \
  --include='*.md' --include='*.yml' --include='*.yaml' --include='*.py' \
  --include='*.json' --include='*.html' --include='*.sh' \
  --exclude-dir='.git' --exclude-dir='site' --exclude-dir='node_modules' \
  --exclude-dir='.claude' --exclude='banned-terms.txt' 2>/dev/null)"

if [ -n "$HITS" ]; then
  echo "SANITIZATION FINDINGS (blockers):"
  echo "$HITS"
  exit 1
fi
echo "sanitize: CLEAN"
exit 0
