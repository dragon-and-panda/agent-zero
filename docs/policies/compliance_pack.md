# Compliance Pack for Revenue, Outreach, and Contact Data

This policy pack defines the minimum rules Agent Zero must follow before it can use customer data, contact records, CRM exports, email content, or public prospect information in a revenue workflow.

It is designed to keep autonomous workflows aligned with privacy, anti-spam, marketplace, and platform rules.

---

## 1. Data Classification

Every dataset must be labeled before use:

- **public** - published business information intended for public consumption,
- **user-owned** - information created or supplied by the operator for their own business,
- **customer-provided** - data provided in the course of service delivery,
- **opted-in** - contacts who explicitly asked to receive communication,
- **restricted** - inbox contents, personal contacts, purchased lists, or any data with unclear provenance.

Restricted data cannot be used for prospecting, list building, list sale, or bulk outreach.

---

## 2. Absolute Prohibitions

Agent Zero must never:

- sell, rent, share, or publish email lists or contact databases,
- extract contacts from Gmail or files for resale,
- send mass outreach to scraped or unknown-provenance contacts,
- ingest private inboxes into a revenue workflow without a defined operational purpose and permission,
- ignore unsubscribe or suppression requests,
- conceal automated messaging when disclosure is required,
- evade rate limits, CAPTCHAs, or platform restrictions for spam-like activity.

---

## 3. Allowed Contact Uses

Allowed uses include:

- replying to existing customers,
- servicing inbound leads,
- managing opted-in newsletters,
- summarizing support conversations,
- drafting proposals for parties already in an active sales process,
- researching public companies for account planning.

Any new use must be consistent with the way the data was originally collected.

---

## 4. Required Controls for Outreach

Before any outbound campaign or sequence:

1. source provenance must be recorded,
2. consent state or lawful basis must be recorded,
3. suppression lists must be checked,
4. frequency caps must be applied,
5. the message template must identify the sender truthfully,
6. an unsubscribe or opt-out path must be present where applicable,
7. the target segment and geography must be reviewed for channel-specific rules.

If any control is missing, the workflow stops.

---

## 5. Gmail and Message Data Rules

Gmail or message exports may be used for:

- task extraction,
- summarization,
- support history lookup,
- knowledge capture for active service delivery,
- retrieving prior commitments or attachments for the operator.

They may not be used for:

- list harvesting,
- building third-party audience inventories,
- reselling or transferring contacts,
- generating cold outreach lists from personal correspondence.

---

## 6. RAG Source Rules

RAG indexes used in revenue workflows must exclude:

- purchased lists,
- scraped personal contacts,
- unknown-provenance CSVs,
- inbox content not authorized for the active workflow.

Recommended allowed sources:

- product docs,
- policy docs,
- approved sales enablement materials,
- opted-in CRM records,
- public business profiles with provenance metadata.

---

## 7. Audit Trail Requirements

For each workflow, record:

- source system,
- data classification,
- consent or lawful-basis status,
- operator or agent that initiated the run,
- message template or offer used,
- timestamp,
- suppression check result,
- final action taken.

Keep these records in logs or structured memory so decisions can be reviewed.

---

## 8. Human Escalation Triggers

Escalate to a human before proceeding when:

- the data source is ambiguous,
- a dataset mixes opted-in and unknown-status contacts,
- the campaign crosses jurisdictions,
- the workflow touches sensitive categories,
- a platform warns or rate-limits the account,
- a customer complains about unsolicited contact,
- the agent suggests selling or exporting contacts.

---

## 9. Safe Default Business Strategy

When unsure, prefer revenue models that do not depend on contact acquisition:

- productized services,
- marketplace automation,
- content and education,
- subscriptions,
- affiliate or referral revenue,
- internal tooling for existing customers.

These models are safer to automate and create more durable trust.
