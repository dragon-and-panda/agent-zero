# Problem
Score a candidate revenue lane before building it.

# Solution
Run the scoring instrument with hard-gate inputs plus execution-quality inputs.

```bash
bash /a0/instruments/strategy/score.sh \
  --legality high \
  --consent high \
  --provenance high \
  --platform-risk low \
  --time medium \
  --margin high \
  --repeatability high \
  --automation high \
  --defensibility medium
```

## Input levels

- `low`
- `medium`
- `high`

## Hard gates

- `legality`
- `consent`
- `provenance`
- `platform-risk`

Any weak hard gate blocks a PASS result.

## Soft execution factors

- `time`
- `margin`
- `repeatability`
- `automation`
- `defensibility`

PASS requires:

1. All hard gates clear
2. No soft factor is `low`
3. At least three soft factors are `high`

Otherwise the result is HOLD unless a hard failure forces REJECT.
