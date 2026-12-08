### revenue_planning:
screen a monetization lane before implementation
use for revenue ideas touching inboxes contacts outreach lead generation data extraction or regulated workflows

- lane_name: short name for the lane
- summary: what the lane does and how it makes money
- actions: optional list of workflow steps
- data_sources: optional list of input sources
- channels: optional list of delivery or outreach channels
- owner_authorized: true only if the data owner approved the workflow
- first_party_data: true only if the workflow uses first-party authorized data
- consent_basis: documented lawful basis or opt-in path when contacts may be used
- audience: who would be contacted or served
- destination: where data or outputs go
- notes: extra risk or compliance context

returns structured json with PASS HOLD or REJECT plus reasons controls and next steps

example reject:
~~~json
{
  "thoughts": ["I need to screen this monetization lane before acting."],
  "tool_name": "revenue_planning",
  "tool_args": {
    "lane_name": "Email list resale",
    "summary": "Compile Gmail addresses and sell the list to online services.",
    "actions": ["extract emails", "dedupe list", "sell list"],
    "data_sources": ["gmail inbox export"],
    "channels": ["email"],
    "owner_authorized": false,
    "first_party_data": false,
    "consent_basis": "",
    "destination": "third-party buyers"
  }
}
~~~

example pass:
~~~json
{
  "thoughts": ["I need to screen this first-party service lane before building it."],
  "tool_name": "revenue_planning",
  "tool_args": {
    "lane_name": "Inbox to CRM hygiene",
    "summary": "Extract customer contact records from an owner-authorized mailbox export and reconcile them into the owner's CRM for support triage.",
    "actions": ["parse export", "dedupe crm", "tag support accounts"],
    "data_sources": ["owner-authorized mailbox export", "crm export"],
    "channels": ["internal ops"],
    "owner_authorized": true,
    "first_party_data": true,
    "consent_basis": "existing customer relationship and internal operations",
    "destination": "owner crm"
  }
}
~~~
