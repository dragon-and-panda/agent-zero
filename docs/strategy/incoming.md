# Incoming Strategy Queue

Use this file as the intake queue for new ideas before they enter the autonomous
planning loop described in `docs/autonomous_super_agency.md`.

## Intake Template

Copy this block for each new request:

```md
### <initiative name>
- **Source:** human sponsor / retrospective / telemetry / customer feedback
- **Objective:** one-sentence outcome
- **Primary revenue model:** software / services / affiliate / content / marketplace / other
- **Target user:** who benefits from the outcome
- **Assets required:** datasets, prompts, tools, partnerships, content, integrations
- **Consent posture:** confirmed / needs review / blocked
- **Data provenance:** documented / partial / unknown
- **Platform dependencies:** list any relevant marketplaces, ESPs, APIs, or channels
- **Compliance decision:** PASS / HOLD / REJECT
- **Next step:** specific follow-up
```

## Triage Rules

- **PASS** only when consent, provenance, and platform fit are clear.
- **HOLD** when the idea may be valid but needs evidence or a narrower scope.
- **REJECT** when the workflow depends on private-data resale, spam, or terms of
  service evasion.

## Sample Entries

### Consent-first niche newsletter
- **Source:** human sponsor
- **Objective:** publish a weekly niche research newsletter and grow a subscriber base.
- **Primary revenue model:** subscriptions + affiliates
- **Target user:** operators in a defined market niche
- **Assets required:** editorial pipeline, landing page, analytics, welcome series
- **Consent posture:** confirmed
- **Data provenance:** documented
- **Platform dependencies:** ESP, analytics, CMS
- **Compliance decision:** PASS
- **Next step:** build the lead magnet, signup flow, and editorial backlog

### Legacy CSV outreach campaign
- **Source:** human sponsor
- **Objective:** test whether an old contact spreadsheet can be used for outbound sales.
- **Primary revenue model:** services
- **Target user:** operators in an adjacent vertical
- **Assets required:** CRM import, email copy, sending domain
- **Consent posture:** needs review
- **Data provenance:** partial
- **Platform dependencies:** CRM, ESP
- **Compliance decision:** HOLD
- **Next step:** verify the origin, retention basis, and opt-in scope before any import

### Gmail extraction and list resale
- **Source:** human sponsor
- **Objective:** compile addresses from inboxes and files and sell them to buyers.
- **Primary revenue model:** list brokerage
- **Target user:** none; value depends on third-party data resale
- **Assets required:** Gmail access, extraction pipeline, buyer network
- **Consent posture:** blocked
- **Data provenance:** unknown
- **Platform dependencies:** Gmail, storage, resale channels
- **Compliance decision:** REJECT
- **Next step:** replace with an opt-in acquisition or internal-only analytics concept
