# Autonomous Revenue System

This guide translates broad "make money autonomously" missions into revenue lanes that are legal, auditable, and compatible with Agent Zero's guardrails.

## Mission

Build repeatable online revenue without relying on privacy-invasive extraction, contact-list brokerage, spam, or unclear data rights.

## Non-starters

The following patterns are out of scope and should be rejected before implementation:

- compiling personal email addresses for sale or resale
- scraping inboxes, websites, or third-party tools for contact databases without explicit authorization
- cold-blast outreach that lacks opt-in consent
- monetization that depends on unclear provenance, deceptive claims, or platform-rule violations

See `docs/policies/compliance_pack.md` for the canonical policy bundle.

## Phase 1 revenue lanes

| Lane | Source data | Delivery model | Monetization | Guardrail |
| --- | --- | --- | --- | --- |
| Inbox to CRM hygiene | Owner-authorized first-party inbox or CRM exports | Consent-only extraction, dedupe, tagging, internal analytics | Setup fee plus recurring maintenance | No resale, no cold outreach, no third-party data |
| Autonomous listing service | Seller-provided assets and listing data | Listing creation, refresh, marketplace optimization | Managed service retainers and performance bonuses | Use only first-party assets and approved channels |
| Research products | Public or licensed non-personal sources | Niche reports, market maps, playbooks | Subscription or project-based research support | Avoid personal data and respect license terms |
| Workflow automation | Client-owned operational systems | Audit-friendly back-office automation | Implementation plus support retainer | Stay inside the client environment unless explicitly authorized otherwise |

## Intake workflow

1. Capture each candidate in `docs/strategy/incoming.md`.
2. Screen ambiguous ideas with `python/tools/revenue_planning.py`.
3. Score viable lanes with `bash instruments/strategy/score.sh ...`.
4. Launch the smallest compliant workflow first.
5. Record outcomes in `docs/programs/agentic_financial_system/journal.md`.

## Handling inbox and email data safely

Google email or mailbox data can only be used for owner-authorized internal workflows such as:

- CRM hygiene
- support triage
- internal analytics
- routing opted-in contacts into client-owned systems

It cannot be used to create a product whose value depends on selling, renting, or brokering the contact data itself.

For a concrete implementation lane, use `docs/programs/agentic_financial_system/inbox_to_crm_playbook.md`.

## Recommended operator sequence

1. Confirm the owner or client explicitly authorized the workflow.
2. Confirm the data is first-party and includes a consent signal.
3. Run the revenue planning tool if the monetization path is even slightly unclear.
4. Use the consent-only extraction instrument on CSV exports, not live third-party inbox scraping.
5. Deliver outputs back into the owner's CRM or analytics environment.
6. Save only the minimum data needed for the service and keep an audit trail.

## Replacement for unsafe list-sale missions

If a mission asks to compile and sell email lists, replace it with one of these compliant alternatives:

- clean and deduplicate an opt-in CRM for a paying client
- classify support and sales signals from a client-owned inbox
- publish seller-owned listings across marketplaces
- produce research reports using public or licensed sources

These lanes preserve the "autonomous revenue" goal while staying inside legal, privacy, and platform boundaries.
