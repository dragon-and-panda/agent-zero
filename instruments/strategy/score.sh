#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 9 ]; then
  echo "usage: $0 <legality> <consent> <provenance> <platform_fit> <time> <margin> <repeatability> <automation> <defensibility>"
  exit 64
fi

normalize() {
  printf '%s' "$1" | tr '[:upper:]' '[:lower:]'
}

validate_rating() {
  case "$1" in
    low|medium|high) ;;
    *)
      echo "invalid rating: $1"
      exit 64
      ;;
  esac
}

legality="$(normalize "$1")"
consent="$(normalize "$2")"
provenance="$(normalize "$3")"
platform_fit="$(normalize "$4")"
time_to_cash="$(normalize "$5")"
margin="$(normalize "$6")"
repeatability="$(normalize "$7")"
automation="$(normalize "$8")"
defensibility="$(normalize "$9")"

for value in \
  "$legality" "$consent" "$provenance" "$platform_fit" \
  "$time_to_cash" "$margin" "$repeatability" "$automation" "$defensibility"
do
  validate_rating "$value"
done

hard_names=("legality" "consent" "provenance" "platform_fit")
hard_values=("$legality" "$consent" "$provenance" "$platform_fit")
soft_names=("time_to_cash" "margin" "repeatability" "automation" "defensibility")
soft_values=("$time_to_cash" "$margin" "$repeatability" "$automation" "$defensibility")

for i in "${!hard_values[@]}"; do
  if [ "${hard_values[$i]}" = "low" ]; then
    echo "Decision: REJECT"
    echo "Reason: hard gate ${hard_names[$i]} is low"
    exit 2
  fi
done

for i in "${!hard_values[@]}"; do
  if [ "${hard_values[$i]}" != "high" ]; then
    echo "Decision: HOLD"
    echo "Reason: hard gate ${hard_names[$i]} is not high"
    exit 1
  fi
done

soft_high=0
for i in "${!soft_values[@]}"; do
  if [ "${soft_values[$i]}" = "low" ]; then
    echo "Decision: HOLD"
    echo "Reason: soft factor ${soft_names[$i]} is low"
    exit 1
  fi
  if [ "${soft_values[$i]}" = "high" ]; then
    soft_high=$((soft_high + 1))
  fi
done

if [ "$soft_high" -ge 3 ]; then
  echo "Decision: PASS"
  echo "Reason: hard gates are high and ${soft_high} soft factors are high"
  exit 0
fi

echo "Decision: HOLD"
echo "Reason: compliant but not attractive enough yet"
exit 1
