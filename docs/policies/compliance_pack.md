# Compliance Pack

This pack defines the minimum guardrails for autonomous monetization workflows inside Agent Zero.

## Hard prohibitions

- do not sell, rent, broker, or trade personal email lists or contact databases
- do not scrape inboxes, mailboxes, or third-party sites for contact data without explicit authorization
- do not run spam, cold-blast, or non-consensual outreach campaigns
- do not ingest or retain third-party personal data when provenance or consent is unclear
- do not bypass platform terms, privacy law, or client data-processing limits for short-term revenue

## Allowed revenue lanes

- first-party service delivery for a consenting owner or client
- crm hygiene, deduplication, and enrichment using owner-authorized data
- internal analytics over a client's own inbox or workflow data
- listing services, research products, and other outputs that do not resell personal data
- automation products that save labor while preserving auditability and consent

## Data handling rules

1. verify provenance before processing data
2. require explicit owner or client authorization for inbox or contact workflows
3. require explicit consent for contact data used in marketing or outreach
4. minimize retention and store summaries instead of raw personal records whenever possible
5. keep an audit trail of what data was used, why it was used, and where outputs were delivered

## Decision framework

Use the following outcomes before building or shipping a monetization workflow:

- `REJECT`: illegal, deceptive, privacy-invasive, or non-consensual
- `HOLD`: potentially legal but missing consent, provenance, or platform checks
- `PASS`: first-party, consented, platform-compliant, and auditable

Use `python/tools/revenue_planning.py` and `instruments/strategy/score.sh` to apply these checks consistently.
