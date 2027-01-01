#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 5 ]]; then
  echo "usage: $0 <legality> <consent> <provenance> <platform_risk> <automation_fit>"
  exit 1
fi

legality="${1,,}"
consent="${2,,}"
provenance="${3,,}"
platform_risk="${4,,}"
automation_fit="${5,,}"

valid_value() {
  [[ "$1" == "low" || "$1" == "medium" || "$1" == "high" ]]
}

for value in "$legality" "$consent" "$provenance" "$platform_risk" "$automation_fit"; do
  if ! valid_value "$value"; then
    echo "invalid value: $value (expected low|medium|high)"
    exit 2
  fi
done

verdict="PASS"
reasons=()

if [[ "$legality" == "low" || "$consent" == "low" || "$provenance" == "low" ]]; then
  verdict="REJECT"
  reasons+=("low legality, consent, or provenance blocks execution")
fi

if [[ "$platform_risk" == "high" ]]; then
  verdict="REJECT"
  reasons+=("high platform risk blocks execution")
fi

if [[ "$verdict" == "PASS" ]]; then
  if [[ "$legality" == "medium" || "$consent" == "medium" || "$provenance" == "medium" || "$platform_risk" == "medium" ]]; then
    verdict="HOLD"
    reasons+=("one or more core compliance dimensions need clarification")
  fi
fi

if [[ "$verdict" == "PASS" && "$automation_fit" == "low" ]]; then
  verdict="HOLD"
  reasons+=("workflow is compliant but poorly suited for autonomous execution")
fi

if [[ ${#reasons[@]} -eq 0 ]]; then
  reasons+=("all primary checks acceptable")
fi

printf 'VERDICT=%s\n' "$verdict"
for reason in "${reasons[@]}"; do
  printf 'REASON=%s\n' "$reason"
done
