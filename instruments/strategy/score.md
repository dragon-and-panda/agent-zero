# Strategy Score Instrument

Use `instruments/strategy/score.sh` to score a proposed monetization workflow before execution.

## Inputs

- legality: low | medium | high
- consent: low | medium | high
- provenance: low | medium | high
- platform_risk: low | medium | high
- automation_fit: low | medium | high

## Output

- PASS: ready for compliant execution
- HOLD: needs clarification or redesign
- REJECT: blocked because legality, consent, provenance, or platform risk is unacceptable

## Example

```bash
./instruments/strategy/score.sh high high high low medium
```
