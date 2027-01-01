# Compliance Pack for Autonomous Revenue Workflows

This policy pack governs any Agent Zero workflow intended to generate revenue, process customer data, or automate outreach.

## Non-negotiable rules

1. **No personal-data brokerage.**
   - Do not compile, sell, rent, trade, or otherwise broker email lists, contact databases, inbox exports, or similar personal-data assets.
   - Reject workflows whose value depends on unclear provenance, scraped identities, or non-consensual profiling.

2. **First-party ownership only.**
   - Personal data may be processed only when the user or their client owns the account or dataset and has authorized the workflow.
   - Authorization must be explicit for inbox exports, CRM migrations, support follow-up lists, or similar customer records.

3. **Consent and purpose limitation.**
   - Opt-in or documented consent is required before using personal data for CRM hygiene, support operations, or customer-success workflows.
   - Data collected for one purpose must not be repurposed for resale, mass prospecting, or audience monetization.

4. **Respect platform terms and law.**
   - Do not activate workflows that rely on scraping protected services, evading platform limits, or violating provider terms.
   - When legality, consent, provenance, or terms-of-service status is unclear, do not proceed.

5. **Prefer compliant monetization lanes.**
   - First-party inbox-to-CRM hygiene
   - Customer-support workflow automation
   - Seller-authorized listing automation
   - Paid research, reporting, and operational intelligence products

## Required activation flow

Before a monetization workflow is activated:

1. Score the lane with `revenue_planning`.
2. Reject it if any hard gate is not clearly high:
   - legality
   - consent
   - provenance
   - tos
3. Use `instruments/strategy/score.sh` for explicit PASS/HOLD/REJECT checks when comparing multiple lanes.
4. Prefer HOLD over activation when the lane is legal but economically weak or not yet defensible.

## Approved data-handling patterns

### Allowed with explicit authorization
- Deduplicating a client-owned Gmail export into a CRM for support follow-up
- Extracting contact metadata from first-party files for migration or customer-success operations
- Enriching seller-owned listing inputs to publish compliant marketplace listings

### Not allowed
- Selling compiled email lists to marketers or brokers
- Turning inbox data into cold-outreach lead databases
- Using scraped or purchased contacts to build acquisition funnels
- Treating "user-owned" data as permission to resell third-party personal information

## Evidence and logging

- Record the selected lane and rationale in `docs/programs/agentic_financial_system/journal.md`.
- Keep incoming opportunities in `docs/strategy/incoming.md`.
- Update the improvement backlog when a new guardrail or playbook is needed.
