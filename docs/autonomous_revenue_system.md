# Autonomous Revenue System

This guide turns the broad idea of a "self-sustaining financial system" into a compliant operating model for Agent Zero. It is designed to support recurring revenue without relying on personal-data resale, inbox scraping, spam, or platform abuse.

## Core rule

Every monetization idea must clear both of these gates before implementation:

1. `python/tools/revenue_planning.py` for PASS / HOLD / REJECT screening
2. `instruments/strategy/score.sh` for operational attractiveness

If either gate fails, the idea does not move forward.

## Hard constraints

- never sell, rent, broker, or trade personal email lists or contact databases
- never scrape inboxes or third-party sites for contacts without explicit authorization
- never run non-consensual outreach or bulk messaging
- never use personal data when provenance, consent, or platform rules are unclear
- prefer services and products that can be audited, repeated, and delivered from first-party inputs

See `docs/policies/compliance_pack.md` for the canonical rules.

## Phase 1 revenue lanes

### 1. Inbox-to-CRM hygiene
- **Input:** owner-authorized inbox exports or CRM exports
- **Output:** consented contact extraction, deduplication, routing notes, and CRM cleanup tasks
- **Monetization:** setup fee plus monthly maintenance
- **Operator playbook:** `docs/programs/agentic_financial_system/inbox_to_crm_playbook.md`

### 2. Autonomous listing service
- **Input:** first-party seller assets, item metadata, marketplace policies
- **Output:** listings, refreshes, pricing suggestions, and buyer-response workflows
- **Monetization:** managed service retainer plus performance incentives
- **Reference:** `docs/autonomous_listing_service.md`

### 3. Research product lane
- **Input:** public or licensed non-personal data
- **Output:** niche intelligence briefs, SOPs, benchmark packs, and implementation help
- **Monetization:** subscriptions, one-off reports, and advisory support

### 4. Workflow automation lane
- **Input:** client-owned operational systems and documented requirements
- **Output:** automations that reduce labor while preserving logs and approvals
- **Monetization:** implementation projects plus support retainers

## Launch sequence

1. Write the idea into `docs/strategy/incoming.md`.
2. Run the `revenue_planning` tool to classify the idea as PASS, HOLD, or REJECT.
3. Score viable ideas with `instruments/strategy/score.sh`.
4. Start with the smallest compliant deliverable.
5. Log outcomes in `docs/programs/agentic_financial_system/journal.md`.
6. Promote reusable SOPs into program docs and instruments.

## Data operations pattern

When personal or contact data is involved:

1. confirm owner or client authorization
2. confirm explicit consent for any marketing-oriented use
3. minimize retention and prefer summaries over raw records
4. keep outputs inside the owner or client environment unless recipients opted in
5. use `instruments/custom/consent_contact_extract/consent_contact_extract.sh` only on first-party CSV exports with explicit consent columns

## Optional analysis layer

If an operator wants to inspect owner-authorized, opt-in CSV outputs in Orange or another local analysis tool, use only the filtered output from the consent extractor or synthetic sample data. Do not load scraped, purchased, or unclear-contact datasets into the workflow.

## What this system is not

This system is not a vehicle for:

- harvesting Gmail or mailbox contacts for resale
- packaging personal inbox data into lead lists
- bypassing provider or marketplace terms for quick cash
- sending cold outreach to people who did not clearly opt in

Those patterns should be marked `REJECT` immediately and replaced with a first-party, consent-based service lane.
