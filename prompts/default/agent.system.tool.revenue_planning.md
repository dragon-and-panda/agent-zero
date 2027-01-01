### revenue_planning:
screen monetization ideas before acting on them
use for legality consent provenance and platform-fit checks
returns PASS HOLD or REJECT with reasons and safer alternatives
use before workflows involving inbox data outreach lead generation scraping or resale
usage:
~~~json
{
    "thoughts": [
        "Need to score this revenue idea before building it",
    ],
    "tool_name": "revenue_planning",
    "tool_args": {
        "idea": "Use first-party support inbox data to clean a client CRM",
        "data_source": "client-owned email export",
        "provenance": "first_party",
        "consent": "opt_in",
        "delivery": "internal analytics and CRM hygiene",
        "monetization": "service retainer",
        "owner_authorized": "true",
        "platform_rules": "approved",
        "notes": "No resale and no cold outreach",
    }
}
~~~
