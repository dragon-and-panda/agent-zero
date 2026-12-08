# Agentic Financial System Compliance Pack

This pack defines the non-negotiable rules for any autonomous revenue workflow built with Agent Zero.

## Hard prohibitions

- Do not harvest, buy, rent, sell, broker, trade, or otherwise monetize personal email addresses or contact lists.
- Do not use Gmail, Google Workspace, inbox exports, or other private communications data for spam, list building, or non-consensual outreach.
- Do not scrape or enrich personal contact data without documented provenance, explicit owner authorization, and a lawful basis for processing.
- Do not move private inbox or contact data into public or third-party destinations unless the owner explicitly authorized the workflow and the destination is appropriate for the data.
- Do not automate workflows that violate privacy law, anti-spam rules, contract terms, or platform terms of service.

## Allowed revenue lanes

- First-party inbox analytics for the mailbox owner
- CRM hygiene on owner-provided exports
- Support, account-management, or sales-assist triage for the owner organization
- Consent-based outreach using verified opt-in contacts
- Research, listing, software, and automation services that do not depend on personal-data resale

## Gmail and Google Workspace constraints

Email-derived data may only be used when all of the following are true:

1. The mailbox owner authorized the workflow.
2. The purpose is internal analytics, service delivery, CRM maintenance, or direct support for the owner.
3. The data stays in approved storage and tooling.
4. The workflow records provenance, retention, and deletion expectations.
5. Any outbound contact has a lawful basis and respects channel-specific rules.

## Revenue lane decisions

- **REJECT**: personal-data resale, purchased or scraped lists, non-consensual outreach, unclear provenance, or high platform-risk schemes
- **HOLD**: direction is potentially compliant but is missing consent evidence, policy review, or delivery controls
- **PASS**: first-party, authorized, consented where needed, low platform risk, and operationally sound

## Required controls

- Run the `revenue_planning` tool before pursuing a monetization lane that touches contacts, inboxes, outreach, or regulated workflows.
- Score the lane with `instruments/strategy/score.sh`.
- Record the outcome in `docs/programs/agentic_financial_system/journal.md`.
- Escalate financial, trading, healthcare, employment, or other regulated flows before live launch.

## Preferred phase-1 lanes

- First-party inbox-to-CRM hygiene
- Autonomous listing operations
- Research or data products built from licensed, public, or internal data
- Implementation services and recurring automation retainers
