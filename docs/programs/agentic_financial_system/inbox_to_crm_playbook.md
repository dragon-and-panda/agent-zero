# Inbox-to-CRM Hygiene Playbook

This playbook describes a compliant service lane for turning owner-authorized inbox or CRM exports into cleaner first-party records and internal follow-up tasks.

## Allowed use

Use this lane only when all of the following are true:

- the data came from the owner or a client who authorized the work
- the export is first-party, not scraped or purchased
- the CSV has an explicit consent or subscription column
- outputs stay inside the owner or client environment unless recipients opted in

## Not allowed

Do not use this workflow to:

- compile or sell contact lists
- extract contacts from personal inboxes without explicit authorization
- run non-consensual outreach
- process third-party, scraped, or unclear-provenance email datasets

## Service outcomes

- consented contact CSV
- duplicate removal notes
- suggested CRM import mapping
- support or sales follow-up flags based on owner-approved rules
- audit notes covering source file, consent field, operator, and delivery destination

## Operator workflow

### 1. Intake

Collect:

- source description
- owner or client approval
- consent model used in the source system
- intended delivery destination
- platform rule check if follow-up messaging is part of the wider project

Record the idea in `docs/strategy/incoming.md` if this is a new revenue variant.

### 2. Screen the idea

Run the `revenue_planning` tool before touching data if the workflow has changed in any meaningful way.

Expected decision for a compliant version of this lane:

- data source: owner-authorized export
- provenance: first_party or client_authorized
- consent: opt_in
- delivery: internal_only
- monetization: setup fee or maintenance retainer

### 3. Extract consented contacts

Run:

```bash
bash instruments/custom/consent_contact_extract/consent_contact_extract.sh \
  instruments/custom/consent_contact_extract/examples/synthetic_opt_in_contacts.csv \
  tmp/consented_contacts_demo.csv
```

The same command shape applies to real first-party CSV exports. The output contains only deduplicated, explicitly consented contacts.

### 4. Review in a local analysis tool

If deeper analysis is needed, open only the filtered output or a synthetic sample in Orange or another local analytics tool. Good analysis tasks include:

- duplicate domain clustering
- consent-rate summaries
- tag suggestions for CRM import
- follow-up queue sizing

Do not import raw, non-consented, or unclear-provenance contact exports into downstream tools.

### 5. Deliverables

Deliver a small package such as:

- `consented_contacts.csv`
- `import_notes.md`
- `audit_log.md`

Recommended audit fields:

- source file name
- owner or client approver
- consent column used
- extraction date
- output destination
- operator notes

## Pricing heuristic

Use these as default planning anchors, not promises:

- one-time cleanup setup: small fixed fee
- recurring hygiene: monthly retainer
- premium add-ons: CRM field mapping, dashboarding, or workflow automation

Only quote delivery that can be fulfilled from first-party and consent-based inputs.

## Expansion paths

Once this lane works reliably, expand into:

- owner-approved support triage
- internal lead routing
- CRM lifecycle tagging
- client-owned workflow automation

Keep every expansion behind the same consent, provenance, and platform-rule checks.
