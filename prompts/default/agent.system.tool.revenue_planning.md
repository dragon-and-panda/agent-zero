### revenue_planning:
screen monetization ideas before activating a workflow
use it for any plan involving revenue, lead generation, customer data, inbox data, or outreach
reject personal-data brokerage, list resale, non-consensual profiling, and unclear provenance

preferred inputs:
- brief: concise description of the lane you want to assess
- owner_authorized: yes/no/unknown
- consent_status: opt-in/documented/unknown
- includes_personal_data: yes/no/unknown
- optional score overrides for legality consent provenance tos time margin repeatability automation defensibility

usage:
~~~json
{
    "thoughts": [
        "I should score this revenue lane before I act on it."
    ],
    "tool_name": "revenue_planning",
    "tool_args": {
        "brief": "Convert a client-owned Gmail export into a deduplicated CRM import for support follow-up.",
        "owner_authorized": "yes",
        "consent_status": "opt-in",
        "includes_personal_data": "yes"
    }
}
~~~
