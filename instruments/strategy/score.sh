#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT_DIR"

python3 - "$@" <<'PY'
import json
import sys

from python.helpers.revenue_planning import evaluate_opportunity

payload = {}
for arg in sys.argv[1:]:
    if "=" not in arg:
        continue
    key, value = arg.split("=", 1)
    payload[key] = value

brief = payload.pop("brief", "").strip()
if not brief:
    raise SystemExit(
        "Usage: bash instruments/strategy/score.sh brief=\"...\" [key=value ...]"
    )

result = evaluate_opportunity(brief=brief, **payload)
print(json.dumps(result, indent=2))
print()
print(result["recommendation"])
PY
