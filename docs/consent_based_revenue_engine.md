# Consent-Based Revenue Engine for Agent Zero

This document adapts Agent Zero's autonomous-agency patterns into a lawful, privacy-respecting revenue system. It is intentionally designed to avoid unsafe or non-compliant practices such as harvesting personal email addresses, scraping inboxes for contacts without a clear operational purpose, or selling contact lists.

Instead, the goal is to help Agent Zero build durable revenue through opt-in audiences, productized services, compliant outbound workflows, and agent-assisted operations.

---

## 1. Non-Negotiable Guardrails

Agent Zero should **not** be configured to:

- scrape or extract personal email addresses from Gmail, PDFs, spreadsheets, or arbitrary files for resale,
- sell, rent, swap, or publish contact lists,
- send unsolicited bulk outreach to individuals without a lawful basis and suppression controls,
- treat private inbox contents as training or monetizable data without explicit permission and a defined business purpose,
- bypass anti-spam, privacy, marketplace, or platform rules.

Any workflow that touches messages, contacts, or CRM data must follow the policy pack in [`docs/policies/compliance_pack.md`](policies/compliance_pack.md).

---

## 2. Safe Revenue Models Agent Zero Can Run

### 2.1 Productized Service Delivery
- Build repeatable service lines such as research briefs, listing optimization, workflow automation, or internal knowledge systems.
- Use agents to handle intake, scoping, delivery drafts, QA, and follow-up.
- Keep a human approval step for contracts, pricing exceptions, and sensitive outputs.

### 2.2 Owned Audience and Newsletter
- Grow a newsletter, community, or subscriber list using explicit opt-in forms.
- Let agents segment subscribers by declared interests, create content calendars, and draft campaigns.
- Respect unsubscribe and retention rules from the start.

### 2.3 Inbound Lead Qualification
- Use public website forms, demo requests, referrals, and user-submitted contact details as the intake layer.
- Score and route leads automatically.
- Draft responses and proposals, but do not message leads who have not initiated or consented to contact where consent is required.

### 2.4 Marketplace and Transaction Automation
- Operate commerce flows such as listing creation, repricing, support triage, and fulfillment updates.
- The existing autonomous listing direction in this repo is a strong fit because the value comes from automation quality rather than personal-data resale.

### 2.5 Compliant B2B Prospect Research
- Research businesses, roles, and public company information.
- Enrich records only from lawful, documented sources and store provenance.
- Use outreach only when the target market, jurisdiction, suppression list, and legal basis have been reviewed.

### 2.6 Affiliate, Education, and Media Products
- Publish guides, comparisons, templates, and playbooks.
- Use agents for research, content production, SEO clustering, and refresh cycles.
- Monetize via subscriptions, sponsorships, affiliate programs, or paid templates.

---

## 3. Approved Use of RAG and Email Data

RAG can be used safely, but only with strict source controls.

### Allowed sources
- user-authored docs,
- internal SOPs and playbooks,
- product documentation,
- explicitly opted-in CRM/contact records,
- support conversations retained for service delivery,
- public business information with documented provenance.

### Restricted sources
- private inboxes used as a contact-harvesting source,
- third-party mailing lists,
- purchased data of unknown provenance,
- files containing personal contacts collected for a different purpose.

### Safe Gmail pattern
If Gmail or exported mail data is used at all, treat it as an **operations dataset**, not a lead-mining dataset. Example allowed uses:
- summarizing customer requests,
- retrieving prior commitments,
- drafting replies to existing customers,
- building internal knowledge from support threads,
- extracting tasks from the user's own communications.

Do **not** use Gmail data to assemble lists for sale or cold outreach.

---

## 4. Orange DataScaping: Safe Role

If Orange DataScaping is available, use it for:
- de-duplicating opted-in contacts,
- segmenting subscribers by interest or lifecycle stage,
- clustering inbound requests,
- identifying churn or upsell patterns,
- visualizing funnel performance.

Do **not** use it to scrape, classify, or package personal emails for resale.

---

## 5. System Design Inside Agent Zero

### 5.1 Core agent roles
- **Apex Orchestrator:** chooses business lines, priorities, and budget envelopes.
- **Risk & Ethics Governor:** blocks workflows that touch restricted data or prohibited outreach.
- **Revenue Operator:** runs approved growth experiments and monitors pipeline health.
- **Offer Builder:** drafts proposals, service pages, bundles, and pricing ladders.
- **Audience Librarian:** manages opt-in records, provenance, consent state, and suppression rules.
- **Delivery Pods:** produce the actual customer value for each service line.

### 5.2 Required memory and knowledge layers
- `knowledge/custom/main/revenue/` for playbooks, ICPs, offer docs, and channel policies.
- `memory/solutions/` for proven sales and delivery patterns.
- `docs/policies/` for compliance bundles referenced by prompts and extensions.

### 5.3 Suggested extensions and instruments
- **Consent gate extension:** halts workflows when source provenance or consent state is missing.
- **Suppression guard:** blocks outreach against unsubscribed or unknown-status contacts.
- **Offer scoring instrument:** ranks monetization opportunities by effort, margin, and compliance risk.
- **Pipeline telemetry instrument:** tracks source, conversion, CAC, LTV, churn risk, and time-to-value.

---

## 6. Phase 1 Roadmap

### Phase 1A - Compliance-first foundation
1. Create and maintain the policy pack under `docs/policies/`.
2. Tag each data source as `public`, `user-owned`, `customer-provided`, `opted-in`, or `restricted`.
3. Prevent agents from using untagged sources for outreach or enrichment.

### Phase 1B - One revenue line with low legal risk
Recommended first revenue lines:
- autonomous listing optimization,
- AI workflow consulting,
- internal knowledge-base setup,
- paid research briefs,
- template or prompt packs.

These lines monetize expertise and automation, not personal-data brokerage.

### Phase 1C - Consent-based audience engine
1. Create landing pages or intake forms with explicit opt-in text.
2. Store consent timestamp, source, and scope.
3. Let agents segment, nurture, and draft campaigns for opted-in contacts only.

### Phase 1D - Measured outbound, if needed
If the operator later enables B2B outbound:
1. restrict it to lawful business contexts,
2. keep source provenance on every record,
3. enforce suppression and frequency caps,
4. require review of templates and compliance rules by jurisdiction.

---

## 7. KPIs That Reward the Right Behavior

Track metrics that encourage durable value creation:

- qualified inbound opportunities,
- proposal acceptance rate,
- revenue per workflow,
- time saved per customer deliverable,
- retention and repeat business,
- refund or complaint rate,
- unsubscribe and spam complaint rate,
- compliance incidents avoided,
- margin after model and tooling costs.

Avoid incentives that reward raw contact volume without consent or conversion quality.

---

## 8. Recommended First Build in This Repo

The highest-leverage safe path is:

1. use the super-agency structure from [`autonomous_super_agency.md`](autonomous_super_agency.md),
2. ground every revenue workflow in the compliance pack,
3. start with a service-led offer such as listing optimization or automation consulting,
4. store only opt-in or service-necessary contact data,
5. let Agent Zero automate research, drafting, fulfillment, and analytics around that offer.

This keeps the system autonomous and profitable without depending on privacy-invasive or legally risky data extraction.
