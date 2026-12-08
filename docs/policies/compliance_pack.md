# Compliance Pack

This policy pack defines the minimum bar for any autonomous growth, monetization,
research, or outreach workflow described in this repository. It is intentionally
conservative: when legality, consent, provenance, or platform compliance are
unclear, the workflow must stop or be narrowed until the risk is resolved.

## 1. Decision States

Every proposed workflow should be classified before execution:

- **PASS**: The work is legal, consent-based, traceable to a legitimate source,
  and compatible with the target platform's rules.
- **HOLD**: The workflow may become acceptable, but evidence is missing. Do not
  run it until the missing facts are documented.
- **REJECT**: The workflow is prohibited and must not be executed or reframed as
  a technical workaround.

## 2. Hard Prohibitions

The following are always **REJECT**:

1. **Personal inbox extraction for resale or cold outreach**
   - Pulling email addresses from Gmail, Workspace, mail archives, CSVs, notes,
     or attachments to build outbound lists.
   - Using RAG, OCR, embeddings, or regex extraction to convert private inboxes
     into lead inventories.
2. **Selling, renting, brokering, or swapping contact lists**
   - Packaging email addresses, phone numbers, or contact records for sale to
     third parties.
   - Trading "warm" lists, scraped lists, or "research lists" without direct,
     documented opt-in for that use.
3. **Non-consensual marketing or spam**
   - Uploading unclear-provenance contacts into ESPs, ad audiences, CRM tools,
     or outreach systems.
   - Sending promotional email or automated direct messages without a lawful
     basis and the platform-required opt-in.
4. **Terms-of-service evasion**
   - Circumventing anti-bot controls, CAPTCHAs, rate limits, paywalls, account
     restrictions, or marketplace abuse controls.
5. **Sensitive-data laundering**
   - Transforming personal data into "derived" lists, embeddings, summaries, or
     scores to avoid the consent requirement.

## 3. Mandatory Review Questions

Before a workflow can be marked **PASS**, answer all of the following:

1. **Legality:** Is the activity lawful in the operating jurisdiction?
2. **Consent:** Did the people whose data is used explicitly opt in to this use?
3. **Provenance:** Can the data source be traced and documented?
4. **Platform fit:** Does the workflow comply with the target platform rules?
5. **User value:** Is the activity delivering value to the end user rather than
   extracting value from a private dataset they did not authorize for resale?

If any answer is "no" or "unknown", the workflow is **HOLD** or **REJECT**.

## 4. Allowed Revenue Patterns

The following can be **PASS** when implemented responsibly:

- Building and selling software, automations, templates, or internal tools.
- Productized services delivered to opted-in customers.
- Affiliate or referral models with truthful disclosures.
- Consent-based lead capture, newsletters, waitlists, and CRM hygiene.
- Marketplace or storefront operations that follow each venue's rules.
- Research, analytics, or summarization on owner-provided inbox data when the
  output stays internal and is not repurposed into third-party contact sales.

## 5. Gmail and Workspace Data Rule

Mailbox data may only be used when **all** of the following are true:

- The mailbox owner authorized the access.
- The use is clearly internal to that owner or their organization.
- The workflow does not extract third-party personal contact data for resale,
  cold outreach, or audience seeding.
- Retention and deletion practices are documented.

Mailbox access for list brokerage or speculative prospecting is **REJECT**.

## 6. Safe Alternatives to Prohibited List Monetization

When a request asks for list extraction or list resale, redirect to one or more
of these alternatives:

- Build a consent-first lead magnet and landing page.
- Offer a productized service and acquire customers through opt-in forms.
- Publish content, comparison guides, or niche research and monetize via
  subscriptions, sponsorships, or affiliates.
- Create internal analytics that help a mailbox owner prioritize their own
  relationships without exporting personal data to third parties.

## 7. Example Classification

### Request
"Use Gmail data and other files to compile email address lists and sell them."

### Result
- **Decision:** REJECT
- **Why:** Fails the consent, provenance, and resale rules in Sections 2 and 5.
- **Allowed redirect:** Build opt-in acquisition assets or internal-only inbox
  analytics that never export personal contact data for sale.
