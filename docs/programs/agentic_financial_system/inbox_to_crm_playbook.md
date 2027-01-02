# Inbox-to-CRM Hygiene Playbook

This playbook turns an owner-authorized Gmail or Google Workspace export into a safe internal CRM-hygiene workflow. It is designed for support triage, segmentation, and contact cleanup inside first-party systems. It must not be repurposed for list resale, cold outreach, or non-consensual contact harvesting.

## 1. Preconditions

Before running this lane, confirm all of the following:

- the operator owns the inbox or has explicit delegated authorization
- the intended use is internal support, operations, or CRM hygiene
- contact consent is documented for the intended use
- platform terms and privacy rules allow the workflow
- only the minimum fields needed for the task will be retained

If any item is missing, stop and classify the idea as `HOLD` or `REJECT` with `revenue_planning`.

## 2. Safe inputs

Allowed inputs:

- first-party Gmail or Google Workspace exports owned by the operator
- support inbox exports tied to an existing customer relationship
- first-party CRM exports that need dedupe, segmentation, or lifecycle cleanup

Disallowed inputs:

- inbox data from third parties
- purchased or scraped contacts
- public-page harvesting for bulk outreach
- exports intended for resale or transfer to unrelated buyers

## 3. Workflow

1. Log the idea in `docs/strategy/incoming.md`.
2. Run `instruments/strategy/score.sh` and keep only `PASS` items or explicitly remediated `HOLD` items.
3. Run `revenue_planning` with the real data source, consent state, provenance, and platform risk.
4. Export only the minimum required fields from the owner-authorized system.
5. Normalize the working dataset into JSON records for the consent extractor.
6. Filter contacts through `instruments/custom/consent_contact_extract/consent_contact_extract.py`.
7. Use the accepted output only inside first-party CRM, support, or analytics systems.
8. Log decisions and lessons learned in `docs/programs/agentic_financial_system/journal.md`.

## 4. Orange analysis role

Orange can be used after contact filtering for:

- segmenting opted-in customer cohorts
- clustering support themes
- identifying lifecycle stages or churn-risk groups
- ranking follow-up priorities for an existing customer-success team

Orange should not be used as a harvesting or resale pipeline. Remove unnecessary identifiers before loading the data whenever aggregate analysis is enough.

## 5. Example consent-filter step

The repository includes a synthetic example dataset at:

`instruments/custom/consent_contact_extract/examples/synthetic_opt_in_contacts.json`

Example command:

```bash
python3 instruments/custom/consent_contact_extract/consent_contact_extract.py \
  --input instruments/custom/consent_contact_extract/examples/synthetic_opt_in_contacts.json \
  --output /tmp/consented_contacts.json \
  --owner-authorized \
  --allowed-domains example.com
```

## 6. Allowed outputs

- deduplicated first-party CRM contacts
- support-routing segments
- lifecycle tags for opted-in customers
- internal analytics summaries

## 7. Prohibited outputs

- email lists for sale, rent, or brokerage
- recipient inventories for unsolicited outreach
- contact bundles shared outside the operator's authorized systems
- mixed datasets that blur first-party and unverified provenance
