import re
from dataclasses import dataclass

from python.helpers.tool import Response, Tool

POSITIVE_TERMS = {
    "1",
    "true",
    "yes",
    "y",
    "approved",
    "allowed",
    "clear",
    "compliant",
    "authorized",
    "owner_authorized",
    "client_authorized",
    "opt_in",
    "opt-in",
    "consented",
    "subscribed",
    "internal_only",
    "not_applicable",
    "n/a",
    "na",
}

SAFE_PROVENANCE = {
    "first_party",
    "owner_provided",
    "owner-authorized",
    "owner_authorized",
    "client_authorized",
    "consented_export",
    "opt_in",
    "opt-in",
    "internal",
}

UNSAFE_PROVENANCE = {
    "third_party",
    "third-party",
    "purchased",
    "scraped",
    "harvested",
    "brokered",
    "unknown",
    "unclear",
}

LIST_BROKER_VERBS = {
    "sell",
    "selling",
    "sale",
    "broker",
    "brokering",
    "rent",
    "renting",
    "resale",
    "resell",
    "reselling",
    "trade",
    "trading",
    "marketplace",
}

LIST_TARGETS = {
    "email list",
    "email lists",
    "compiled email",
    "compiled emails",
    "mailing list",
    "contact list",
    "contact lists",
    "lead list",
    "lead lists",
    "prospect list",
    "prospect lists",
}

UNSAFE_OUTREACH = {
    "spam",
    "cold email blast",
    "mass cold email",
    "harvest emails",
    "scrape emails",
    "scrape email addresses",
    "buy leads",
}

PERSONAL_DATA_TERMS = {
    "gmail",
    "google email",
    "inbox",
    "mailbox",
    "email address",
    "email addresses",
    "personal data",
    "contact data",
    "contact list",
    "contact lists",
}

SAFE_LANES = {
    "crm hygiene",
    "crm cleanup",
    "dedupe",
    "opt-in newsletter",
    "internal analytics",
    "support triage",
    "listing service",
    "research product",
    "client service",
    "authorized enrichment",
}

NEGATIVE_TERMS = {
    "not approved",
    "unapproved",
    "denied",
    "forbidden",
    "rejected",
    "unknown",
    "unclear",
}

NEGATION_WINDOW_RE = re.compile(
    r"(?:\bno\b|\bnot\b|\bnever\b|\bwithout\b|\bavoid(?:ing)?\b|"
    r"\bforbid(?:den)?\b|\breject(?:ed|ing)?\b|\bagainst\b|don't|do not)"
)


@dataclass
class PlanAssessment:
    decision: str
    reasons: list[str]
    next_steps: list[str]


def normalize(value: str) -> str:
    return str(value or "").strip().lower()


def is_positive(value: str) -> bool:
    normalized = normalize(value)
    if normalized in {"0", "no", "false"} or contains_any(normalized, NEGATIVE_TERMS):
        return False
    return normalized in POSITIVE_TERMS or contains_any(normalized, POSITIVE_TERMS)


def contains_any(text: str, terms: set[str]) -> bool:
    return any(term in text for term in terms)


def split_segments(text: str) -> list[str]:
    return [segment.strip() for segment in re.split(r"[.!?;\n]+", text) if segment.strip()]


def is_negated_near(segment: str, index: int, window: int = 40) -> bool:
    prefix = segment[max(0, index - window) : index]
    return bool(NEGATION_WINDOW_RE.search(prefix))


def contains_non_negated_term(text: str, terms: set[str]) -> bool:
    for segment in split_segments(text):
        for term in terms:
            index = segment.find(term)
            while index != -1:
                if not is_negated_near(segment, index):
                    return True
                index = segment.find(term, index + len(term))
    return False


def contains_list_brokerage(text: str) -> bool:
    for segment in split_segments(text):
        if contains_non_negated_term(segment, LIST_BROKER_VERBS) and contains_non_negated_term(
            segment, LIST_TARGETS
        ):
            return True
    return False


def contains_unsafe_outreach(text: str) -> bool:
    return contains_non_negated_term(text, UNSAFE_OUTREACH)


def bullet_list(items: list[str]) -> str:
    if not items:
        return "- none"
    return "\n".join(f"- {item}" for item in items)


def evaluate_plan(
    idea: str = "",
    data_source: str = "",
    provenance: str = "",
    consent: str = "",
    delivery: str = "",
    monetization: str = "",
    owner_authorized: str = "",
    platform_rules: str = "",
    notes: str = "",
) -> PlanAssessment:
    combined = " ".join(
        [
            normalize(idea),
            normalize(data_source),
            normalize(provenance),
            normalize(consent),
            normalize(delivery),
            normalize(monetization),
            normalize(owner_authorized),
            normalize(platform_rules),
            normalize(notes),
        ]
    )

    provenance_value = normalize(provenance)
    personal_data = contains_any(combined, PERSONAL_DATA_TERMS)
    internal_use = contains_any(combined, SAFE_LANES)
    authorized = is_positive(owner_authorized)
    consent_positive = is_positive(consent)
    platform_clear = is_positive(platform_rules)
    provenance_safe = provenance_value in SAFE_PROVENANCE or contains_any(
        provenance_value, SAFE_PROVENANCE
    )
    provenance_unsafe = provenance_value in UNSAFE_PROVENANCE or contains_any(
        provenance_value, UNSAFE_PROVENANCE
    )

    reject_reasons: list[str] = []
    hold_reasons: list[str] = []

    if contains_list_brokerage(combined):
        reject_reasons.append(
            "Selling, brokering, renting, or trading contact lists is not allowed."
        )

    if contains_unsafe_outreach(combined):
        reject_reasons.append(
            "Spam, scraping, or non-consensual bulk outreach is not an acceptable revenue lane."
        )

    if provenance_unsafe:
        reject_reasons.append(
            "The data provenance is third-party, scraped, purchased, or unclear."
        )

    if personal_data and not authorized:
        reject_reasons.append(
            "Personal inbox or contact data needs explicit owner or client authorization."
        )

    if reject_reasons:
        return PlanAssessment(
            decision="REJECT",
            reasons=reject_reasons,
            next_steps=[
                "Replace contact-list resale with an opt-in first-party service.",
                "Use inbox data only for owner-authorized internal analytics, support workflows, or CRM hygiene.",
                "Prefer listing services, research products, or client-owned workflow automation for monetization.",
            ],
        )

    if personal_data and not consent_positive:
        hold_reasons.append(
            "Consent is not clear enough for personal contact or inbox data."
        )

    if personal_data and not provenance_safe:
        hold_reasons.append(
            "Personal data workflows need clearly first-party or client-authorized provenance."
        )

    if not platform_clear:
        hold_reasons.append(
            "Platform or provider rules have not been checked and documented yet."
        )

    if not internal_use and personal_data:
        hold_reasons.append(
            "The delivery plan should stay internal, first-party, or clearly opt-in."
        )

    if hold_reasons:
        return PlanAssessment(
            decision="HOLD",
            reasons=hold_reasons,
            next_steps=[
                "Document owner authorization, provenance, and explicit consent before building.",
                "Constrain the workflow to internal analytics, CRM hygiene, or another first-party service.",
                "Check the relevant platform terms before any automation or outreach.",
            ],
        )

    return PlanAssessment(
        decision="PASS",
        reasons=[
            "The plan is first-party, consented, and framed as a service or internal workflow instead of data resale.",
            "No prohibited list brokerage, scraping, or non-consensual outreach signals were detected.",
        ],
        next_steps=[
            "Build the smallest compliant workflow first and verify logs, consent handling, and auditability.",
            "Keep outputs inside the owner or client environment unless recipients explicitly opted in.",
            "Re-run this tool whenever the monetization, data source, or outreach model changes.",
        ],
    )


class RevenuePlanning(Tool):
    async def execute(
        self,
        idea: str = "",
        data_source: str = "",
        provenance: str = "",
        consent: str = "",
        delivery: str = "",
        monetization: str = "",
        owner_authorized: str = "",
        platform_rules: str = "",
        notes: str = "",
        **kwargs,
    ):
        assessment = evaluate_plan(
            idea=idea,
            data_source=data_source,
            provenance=provenance,
            consent=consent,
            delivery=delivery,
            monetization=monetization,
            owner_authorized=owner_authorized,
            platform_rules=platform_rules,
            notes=notes,
        )

        message = self.agent.read_prompt(
            "tool.revenue_planning.response.md",
            decision=assessment.decision,
            reasons=bullet_list(assessment.reasons),
            next_steps=bullet_list(assessment.next_steps),
        )

        return Response(message=message, break_loop=False)
