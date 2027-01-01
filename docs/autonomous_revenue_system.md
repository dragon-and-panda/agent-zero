# Autonomous Revenue System

This document translates broad "make money autonomously" goals into a compliant operating model for Agent Zero.

## Mission

Build a self-sustaining revenue system that favors repeatable, lawful, and low-touch workflows over one-off hacks or data-brokerage shortcuts.

## Revenue lanes

### Lane 1: First-party inbox-to-CRM hygiene
- **What it does:** Convert user- or client-authorized inbox exports into deduplicated CRM records for support, retention, or migration work.
- **Why it is viable:** Fast to deliver, easy to audit, and useful for real businesses.
- **Guardrails:** Requires explicit ownership, documented consent, and a non-brokerage purpose.
- **Suggested tooling:** `revenue_planning`, `instruments/custom/consent_contact_extract/`, knowledge files, and reporting docs.

### Lane 2: Autonomous listing service
- **What it does:** Turn seller-owned inventory photos and notes into polished marketplace listings and buyer-response workflows.
- **Why it is viable:** Reuses the marketplace automation blueprint and avoids regulated personal-data resale.
- **Reference:** `docs/autonomous_listing_service.md`

### Lane 3: Research and operational intelligence products
- **What it does:** Package research, reporting, dashboards, or operational audits as paid deliverables.
- **Why it is viable:** High trust, low compliance risk, and a good fit for autonomous agents plus RAG.

## Activation standard

Every candidate lane must clear two gates before activation:

1. **Compliance gate:** `revenue_planning` must not return `REJECT`.
2. **Economics gate:** `instruments/strategy/score.sh` should return `PASS` when the lane is attractive enough to prioritize, or `HOLD` when it is compliant but weak.

## What not to do

- Do not sell or rent email lists.
- Do not build acquisition loops around scraped, purchased, or unclear-provenance personal data.
- Do not treat inbox access as permission to monetize third-party identities.

## Recommended operating loop

1. Capture candidate lanes in `docs/strategy/incoming.md`.
2. Screen each lane with `revenue_planning`.
3. Score survivors with `instruments/strategy/score.sh`.
4. Log accepted work in the financial-system journal.
5. Improve prompts, tools, or instruments after every meaningful lesson.
