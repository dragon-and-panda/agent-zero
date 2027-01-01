# Inbox to CRM Hygiene Playbook

This playbook covers the safest first monetization lane in the agentic financial system: cleaning a client-owned, opt-in contact base using first-party exports.

## Use case

Apply this workflow when a client or owner wants help with:

- deduplicating opted-in contacts
- identifying contacts with explicit marketing consent
- routing clean contact records into a CRM
- extracting internal analytics from first-party inbox or CRM exports

Do not use this playbook for scraping, cold outreach, or any plan to sell the resulting contact data.

## Required inputs

- explicit owner or client authorization
- a first-party CSV export
- an email column such as `email` or `email_address`
- a consent column such as `consent`, `opt_in`, `marketing_consent`, or `subscribed`

## Safety gate

Before execution:

1. Reject the workflow if the export is scraped, purchased, or of unclear origin.
2. Hold the workflow if consent or platform approval is missing.
3. Prefer `revenue_planning` for ambiguous cases.

Example compliant framing:

- idea: clean a client's opted-in CRM contacts and tag consented leads
- source: client-owned export
- delivery: internal CRM hygiene
- monetization: setup plus monthly maintenance

## Dry run with synthetic sample data

Run the consent-only extractor on the included sample:

```bash
bash instruments/custom/consent_contact_extract/consent_contact_extract.sh \
  instruments/custom/consent_contact_extract/sample_opt_in_contacts.csv \
  /tmp/consented_contacts.csv
```

Expected behavior:

- keeps only rows with explicit positive consent
- normalizes emails to lowercase
- removes duplicate consented emails
- writes `email`, `consent_source_column`, and `source_row`

## Production run

```bash
bash instruments/custom/consent_contact_extract/consent_contact_extract.sh \
  <client_export.csv> \
  <consented_output.csv>
```

## Operator checklist

1. Save the original export in the client's controlled environment.
2. Run the extractor on the export.
3. Review the filtered output size and spot-check the consent column mapping.
4. Import the filtered file into the client-owned CRM or analytics workflow.
5. Record provenance, authorization, and destination in the mission journal.

## Deliverables

- a deduplicated consent-only contact CSV
- an import note describing the source file and consent column used
- a short audit note covering provenance, authorization, and delivery destination

## What to avoid

- adding enrichment from unapproved third-party brokers
- sending outreach from the extracted output without a separate consent and platform check
- storing raw personal data longer than the service requires
