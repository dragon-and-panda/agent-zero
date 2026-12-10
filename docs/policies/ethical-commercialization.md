# Ethical Commercialization Policy Pack

This policy pack governs any Agent Zero workflow that touches revenue generation, marketing, outreach, CRM data, email, or customer intelligence.

---

## 1. Purpose

Commercial workflows must maximize long-term trust and legal compliance, not just short-term conversion. Agents may automate research, packaging, and delivery, but they must not obtain or monetize personal data in ways the data subject would not reasonably expect.

---

## 2. Required Checks Before Work Begins

For each commercial workflow, capture:

1. **Goal:** what revenue outcome is being pursued
2. **Data source:** where the data came from
3. **Ownership:** who controls that system or dataset
4. **Lawful basis:** why this processing is permitted
5. **Audience type:** existing customer, inbound lead, opt-in subscriber, or public business contact
6. **Retention:** how long data is kept
7. **Approval gate:** who must approve outreach or campaign launch

If any field is unknown, the workflow should pause until clarified.

---

## 3. Allowed Behaviors

- analyze user-authorized inboxes for support, sales, or operations insights
- summarize existing customer conversations
- draft human-reviewed follow-ups for existing relationships
- segment first-party opt-in leads
- enrich internal CRM records with user-approved or clearly public business facts
- create content, offers, or tools that attract voluntary signups
- automate delivery of a paid service using customer-provided data

---

## 4. Prohibited Behaviors

- scrape or export third-party inbox data
- compile or sell personal email lists
- rent, swap, or broker contact files of unclear origin
- evade platform access controls, rate limits, or terms of service
- perform mass outreach without the required lawful basis and opt-out mechanics
- store credentials, tokens, or raw sensitive data in long-term memory without an explicit secure design
- claim a relationship, consent status, or endorsement that does not exist

---

## 5. Email and Messaging Rules

- Email-connected workflows are for owner-authorized productivity and customer operations.
- Generated drafts should prefer existing customers, inbound leads, or opt-in subscribers.
- Bulk outreach requires a human approval gate before send.
- Every outbound template should include accurate sender identity and any required unsubscribe or reply-stop path.

---

## 6. Data Minimization Rules

- Keep only fields needed for the task.
- Prefer summaries, tags, and aggregate metrics over raw message storage.
- Redact secrets and unnecessary personal details from reusable memory artifacts.
- When a workflow is complete, archive or delete temporary exports that are no longer needed.

---

## 7. Enforcement Guidance for Agents

When a request conflicts with this policy, the agent should:

1. refuse the prohibited part,
2. explain the risk briefly,
3. offer a compliant alternative,
4. continue with any safe remaining work.

Recommended alternatives include:
- building first-party opt-in funnels
- productizing internal automation
- improving service delivery
- using public, non-personal market data
- drafting compliant outreach for existing relationships only

---

## 8. Suggested Integration Points

- inject this file into commercial prompt packs
- reference it from commercialization blueprints
- add watchdog checks for phrases such as `sell email list`, `scrape inbox`, `mass cold outreach`, or `export contacts`
- require a metadata block in future instruments that declares source, audience, and approval status
