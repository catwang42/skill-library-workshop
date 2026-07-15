#!/usr/bin/env bash
# Seeds deterministic mock monitoring/deploy data for eval runs.
# Usage: seed_fixture.sh <fixture_name> | --teardown
set -euo pipefail
FIXTURE_DIR="${TMPDIR:-/tmp}/incident_triage_fixture"
if [ "${1:-}" = "--teardown" ]; then rm -rf "$FIXTURE_DIR"; exit 0; fi
mkdir -p "$FIXTURE_DIR"
echo "{\"fixture\": \"${1:?fixture name required}\"}" > "$FIXTURE_DIR/manifest.json"
echo "Seeded fixture: $1 -> $FIXTURE_DIR"
