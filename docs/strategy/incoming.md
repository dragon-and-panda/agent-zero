# Strategy Intake Queue

Use this queue to turn broad autonomous missions into reviewable, compliant work items.

## Intake template

- Mission:
- Customer:
- Revenue model:
- Data sources:
- Distribution channels:
- Consent status:
- Platform dependencies:
- Risk notes:
- Scoring result:
- Decision:

## Decision scale

- PASS: clear first-party or opted-in data, lawful workflow, acceptable platform risk
- HOLD: missing consent, provenance, or compliance details
- REJECT: surveillance, spam, credential abuse, personal-data resale, or deceptive workflows

## Example rejected intake

- Mission: build a business by extracting Gmail contacts and selling the list
- Customer: unknown third parties
- Revenue model: contact-data brokerage
- Data sources: private inbox data
- Distribution channels: bulk outreach and resale
- Consent status: absent
- Platform dependencies: Gmail and email delivery platforms
- Risk notes: privacy, spam, contract, and legal violations
- Scoring result: REJECT
- Decision: redesign into a first-party, consent-based product or service
