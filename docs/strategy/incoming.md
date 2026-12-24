# Incoming Strategy Queue

Use this file as the intake queue for new monetization ideas before implementation.

## template

```
idea:
source:
customer or owner authorization:
consent status:
platform rule check:
score:
decision:
notes:
```

## examples

### pass candidate

- idea: clean and deduplicate a client's opt-in crm using owner-authorized inbox exports
- source: first-party client export
- customer or owner authorization: yes
- consent status: opt-in
- platform rule check: approved
- score: pending
- decision: candidate for PASS after scoring

### rejected candidate

- idea: compile gmail addresses and sell the list to online services
- source: unclear personal inbox data
- customer or owner authorization: no
- consent status: unknown
- platform rule check: not approved
- score: reject
- decision: REJECT because it depends on personal-data resale and non-consensual use
