#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  score.sh <impact> <effort> <legality_risk> <consent_risk> <provenance_risk> <platform_risk> [automation_fit]

Accepted values for every field: low | medium | high

Examples:
  ./score.sh high medium low low low low high
  ./score.sh medium low low medium low low medium
EOF
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

if [[ $# -lt 6 || $# -gt 7 ]]; then
  usage
  exit 1
fi

normalize_level() {
  case "$1" in
    low|medium|high) printf '%s\n' "$1" ;;
    *)
      echo "invalid level: $1" >&2
      exit 1
      ;;
  esac
}

score_positive() {
  case "$1" in
    low) echo 1 ;;
    medium) echo 2 ;;
    high) echo 3 ;;
  esac
}

score_inverse() {
  case "$1" in
    low) echo 3 ;;
    medium) echo 2 ;;
    high) echo 1 ;;
  esac
}

impact="$(normalize_level "$1")"
effort="$(normalize_level "$2")"
legality_risk="$(normalize_level "$3")"
consent_risk="$(normalize_level "$4")"
provenance_risk="$(normalize_level "$5")"
platform_risk="$(normalize_level "$6")"
automation_fit="$(normalize_level "${7:-medium}")"

reject() {
  printf 'Decision: REJECT\nReason: %s\n' "$1"
  exit 0
}

hold() {
  printf 'Decision: HOLD\nReason: %s\n' "$1"
  exit 0
}

# Hard gates come first: an attractive score never overrides them.
if [[ "$legality_risk" == "high" ]]; then
  reject "Legality risk is high."
fi

if [[ "$consent_risk" == "high" ]]; then
  reject "Consent risk is high."
fi

if [[ "$provenance_risk" == "high" ]]; then
  reject "Data provenance risk is high."
fi

if [[ "$consent_risk" == "medium" ]]; then
  hold "Consent needs stronger evidence before execution."
fi

if [[ "$provenance_risk" == "medium" ]]; then
  hold "Data provenance needs stronger documentation before execution."
fi

if [[ "$platform_risk" == "high" ]]; then
  hold "Platform or terms-of-service risk is too high."
fi

impact_score="$(score_positive "$impact")"
automation_score="$(score_positive "$automation_fit")"
effort_score="$(score_inverse "$effort")"
legal_score="$(score_inverse "$legality_risk")"
platform_score="$(score_inverse "$platform_risk")"

total=$((impact_score + automation_score + effort_score + legal_score + platform_score))

printf 'Decision: %s\n' "$(
  if (( total >= 12 )); then
    echo PASS
  elif (( total >= 9 )); then
    echo HOLD
  else
    echo REJECT
  fi
)"
printf 'Score: %s/15\n' "$total"
printf 'Inputs: impact=%s effort=%s legality_risk=%s consent_risk=%s provenance_risk=%s platform_risk=%s automation_fit=%s\n' \
  "$impact" "$effort" "$legality_risk" "$consent_risk" "$provenance_risk" "$platform_risk" "$automation_fit"
