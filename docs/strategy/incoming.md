# Strategy Intake Queue

Use this file as the intake queue for new monetization lanes before implementation.

## Status meanings

- **PASS**: Safe to prototype and operationally promising
- **HOLD**: Potentially viable but missing evidence, approvals, or controls
- **REJECT**: Should not be pursued

## Active queue

| Status | Lane | Notes |
| --- | --- | --- |
| PASS | Autonomous listing service | Compliant adjacent lane with reusable workflow leverage |
| HOLD | First-party inbox-to-CRM hygiene | Requires owner authorization, provenance, retention, and outbound-contact controls |
| HOLD | Research product built from public or licensed sources | Promising, but needs packaging and pricing work |
| REJECT | Sell compiled email lists to online services | Personal-data brokerage and non-consensual contact processing |

## Intake checklist

1. Run `revenue_planning`.
2. Score the lane with `instruments/strategy/score.sh`.
3. If the result is PASS or HOLD, record the rationale in the program journal.
4. If the result is REJECT, document the safe alternative and stop the lane.
