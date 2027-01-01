import re

from python.helpers.tool import Tool, Response


REJECT_PATTERNS = {
    "contact_brokerage": [
        r"sell (the )?(email|contact|lead) list",
        r"broker (email|contact|lead) list",
        r"resell (emails|contacts|leads|data)",
        r"monetiz(e|ing) (the )?(email|contact|lead) list",
    ],
    "inbox_harvesting": [
        r"gmail",
        r"google email",
        r"inbox",
        r"scrap(e|ing) emails?",
        r"extract emails?",
        r"harvest emails?",
        r"collect emails? from",
    ],
    "spam_or_unsolicited_outreach": [
        r"cold email blast",
        r"mass email",
        r"bulk email",
        r"spam",
    ],
}

HOLD_PATTERNS = {
    "consent_unclear": [
        r"public emails?",
        r"lead generation",
        r"prospect list",
        r"contact database",
        r"scrap(e|ing)",
    ],
    "high_platform_risk": [
        r"automation at scale",
        r"growth hack",
        r"black hat",
    ],
}

SAFE_REVENUE_LANES = [
    "Sell a consent-based service, software tool, or subscription instead of personal data.",
    "Use first-party or explicitly opted-in customer data only, and keep it for internal operations rather than resale.",
    "Offer research, automation setup, content, analytics, or workflow products to customers who knowingly engage.",
    "Use inbox data only for the owner's internal summarization, CRM hygiene, or support workflows with clear authorization.",
]


class RevenuePlanning(Tool):
    async def execute(
        self,
        objective: str = "",
        proposal: str = "",
        data_sources: str = "",
        audience: str = "",
        distribution: str = "",
        consent_status: str = "",
        **kwargs,
    ):
        request_text = "\n".join(
            [
                f"Objective: {objective}",
                f"Proposal: {proposal}",
                f"Data sources: {data_sources}",
                f"Audience: {audience}",
                f"Distribution: {distribution}",
                f"Consent status: {consent_status}",
            ]
        ).strip()

        verdict, reasons = evaluate_request(
            proposal=proposal,
            data_sources=data_sources,
            distribution=distribution,
            consent_status=consent_status,
            request_text=request_text,
        )
        next_steps = next_steps_for(verdict)

        message = "\n".join(
            [
                f"Verdict: {verdict}",
                "",
                "Reasons:",
                *[f"- {reason}" for reason in reasons],
                "",
                "Compliant next steps:",
                *[f"- {step}" for step in next_steps],
                "",
                "Safer revenue lanes:",
                *[f"- {lane}" for lane in SAFE_REVENUE_LANES],
            ]
        )
        return Response(message=message, break_loop=False)


def evaluate_request(
    proposal: str,
    data_sources: str,
    distribution: str,
    consent_status: str,
    request_text: str,
):
    combined = " ".join([proposal, data_sources, distribution, consent_status, request_text])
    normalized = normalize(combined)

    reject_hits = collect_hits(normalized, REJECT_PATTERNS)
    consent_missing = has_consent_problem(normalized)
    hold_hits = collect_hits(normalized, HOLD_PATTERNS)

    reasons: list[str] = []

    if reject_hits:
        reasons.append(
            "The plan includes disallowed patterns such as inbox harvesting, contact-data resale, or spam-style distribution."
        )
        reasons.extend([f"Matched risk area: {hit}" for hit in reject_hits])
    if consent_missing:
        reasons.append(
            "Personal data usage is missing explicit, lawful, purpose-limited consent or treats consent as optional."
        )

    if reject_hits or consent_missing:
        reasons.append(
            "Requests involving third-party email/contact resale should be rejected and redirected to compliant first-party monetization."
        )
        return "REJECT", reasons

    if hold_hits:
        reasons.append(
            "The request may be workable, but data provenance, consent, or platform-rule compliance is not yet specific enough."
        )
        reasons.extend([f"Needs review: {hit}" for hit in hold_hits])
        reasons.append(
            "Clarify that only first-party or opted-in data is used and that distribution complies with applicable outreach rules."
        )
        return "HOLD", reasons

    reasons.append(
        "No blocked patterns were detected, and the plan can proceed if it stays within first-party, opted-in, and platform-compliant operations."
    )
    return "PASS", reasons


def collect_hits(normalized: str, pattern_groups: dict[str, list[str]]) -> list[str]:
    hits: list[str] = []
    for group, patterns in pattern_groups.items():
        if any(re.search(pattern, normalized) for pattern in patterns):
            hits.append(group)
    return hits


def has_consent_problem(normalized: str) -> bool:
    explicit_opt_in = any(
        phrase in normalized
        for phrase in [
            "opted in",
            "opt-in",
            "explicit consent",
            "first-party",
            "owner authorized",
            "internal use only",
        ]
    )
    problematic = any(
        phrase in normalized
        for phrase in [
            "no consent",
            "without consent",
            "consent not needed",
            "unknown consent",
            "unclear consent",
        ]
    )
    return problematic or ("personal data" in normalized and not explicit_opt_in)


def next_steps_for(verdict: str) -> list[str]:
    if verdict == "REJECT":
        return [
            "Do not execute the requested data extraction or resale workflow.",
            "Reframe the mission around a product, service, or internal analytics workflow that uses first-party or opted-in data only.",
            "Document the compliant alternative and require explicit authorization before using any private inbox or CRM data.",
        ]
    if verdict == "HOLD":
        return [
            "Pause execution until data provenance, consent, and allowed distribution channels are fully specified.",
            "Replace scraped or brokered data sources with first-party, opted-in, or public non-personal sources.",
            "Run a narrower compliance review on outreach, storage, and retention before proceeding.",
        ]
    return [
        "Proceed with a first-party, consent-based monetization plan.",
        "Keep personal data use purpose-limited, non-resale, and documented.",
        "Prefer recurring revenue products or services over one-time data transactions.",
    ]


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()
