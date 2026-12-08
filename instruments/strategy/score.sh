#!/usr/bin/env bash

set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  score.sh \
    --legality <low|medium|high> \
    --consent <low|medium|high> \
    --provenance <low|medium|high> \
    --platform-risk <low|medium|high> \
    --time <low|medium|high> \
    --margin <low|medium|high> \
    --repeatability <low|medium|high> \
    --automation <low|medium|high> \
    --defensibility <low|medium|high>

Outputs:
  RESULT=PASS|HOLD|REJECT
  SUMMARY=<human readable summary>
EOF
}

validate_level() {
  case "$1" in
    low|medium|high) ;;
    *)
      echo "Invalid level: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
}

legality=""
consent=""
provenance=""
platform_risk=""
time_value=""
margin=""
repeatability=""
automation=""
defensibility=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --legality)
      legality="${2:-}"
      shift 2
      ;;
    --consent)
      consent="${2:-}"
      shift 2
      ;;
    --provenance)
      provenance="${2:-}"
      shift 2
      ;;
    --platform-risk)
      platform_risk="${2:-}"
      shift 2
      ;;
    --time)
      time_value="${2:-}"
      shift 2
      ;;
    --margin)
      margin="${2:-}"
      shift 2
      ;;
    --repeatability)
      repeatability="${2:-}"
      shift 2
      ;;
    --automation)
      automation="${2:-}"
      shift 2
      ;;
    --defensibility)
      defensibility="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

for value in \
  "$legality" \
  "$consent" \
  "$provenance" \
  "$platform_risk" \
  "$time_value" \
  "$margin" \
  "$repeatability" \
  "$automation" \
  "$defensibility"; do
  if [[ -z "$value" ]]; then
    echo "Missing required arguments." >&2
    usage >&2
    exit 2
  fi
  validate_level "$value"
done

result="HOLD"
declare -a reasons=()

if [[ "$legality" == "low" || "$consent" == "low" || "$provenance" == "low" || "$platform_risk" == "high" ]]; then
  result="REJECT"
  [[ "$legality" == "low" ]] && reasons+=("legality failed")
  [[ "$consent" == "low" ]] && reasons+=("consent failed")
  [[ "$provenance" == "low" ]] && reasons+=("data provenance failed")
  [[ "$platform_risk" == "high" ]] && reasons+=("platform risk too high")
else
  if [[ "$legality" == "medium" || "$consent" == "medium" || "$provenance" == "medium" || "$platform_risk" == "medium" ]]; then
    reasons+=("hard gates need more evidence")
  fi

  high_count=0
  low_soft=0
  for soft_value in "$time_value" "$margin" "$repeatability" "$automation" "$defensibility"; do
    [[ "$soft_value" == "high" ]] && high_count=$((high_count + 1))
    [[ "$soft_value" == "low" ]] && low_soft=$((low_soft + 1))
  done

  if (( low_soft > 0 )); then
    reasons+=("at least one execution factor is weak")
  fi

  if [[ "${#reasons[@]}" -eq 0 && "$high_count" -ge 3 ]]; then
    result="PASS"
    reasons+=("hard gates clear and execution quality is strong")
  elif [[ "${#reasons[@]}" -eq 0 ]]; then
    reasons+=("hard gates clear but execution quality is not strong enough yet")
  fi
fi

summary=""
for reason in "${reasons[@]}"; do
  if [[ -n "$summary" ]]; then
    summary="$summary; "
  fi
  summary="$summary$reason"
done

echo "RESULT=$result"
echo "SUMMARY=$summary"
