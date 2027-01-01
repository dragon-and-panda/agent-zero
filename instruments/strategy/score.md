# Problem
Score a candidate revenue lane with explicit PASS / HOLD / REJECT output.

# Solution
1. Provide the candidate summary as `brief="..."`.
2. Optionally pass explicit score overrides as `key=value` pairs for:
   - legality
   - consent
   - provenance
   - tos
   - time
   - margin
   - repeatability
   - automation
   - defensibility
3. Run:
   `bash /a0/instruments/strategy/score.sh brief="..." owner_authorized=yes consent_status=opt-in includes_personal_data=yes`
4. Prefer PASS lanes, keep HOLD lanes in backlog, and reject REJECT lanes.
