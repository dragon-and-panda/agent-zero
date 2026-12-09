# Problem
Score a monetization idea before building it.

# Solution
1. Rate each factor as `low`, `medium`, or `high` in this order:
   - legality
   - consent
   - provenance
   - platform fit
   - time to first cash
   - margin
   - repeatability
   - automation leverage
   - defensibility
2. Run:
   - `bash instruments/strategy/score.sh <legality> <consent> <provenance> <platform_fit> <time> <margin> <repeatability> <automation> <defensibility>`
3. Use the result:
   - `REJECT` if a hard gate is low
   - `HOLD` if hard gates are not all high or if soft factors are weak
   - `PASS` only when hard gates are high, no soft factor is low, and at least three soft factors are high
