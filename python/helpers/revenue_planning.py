from __future__ import annotations

from typing import Any

HARD_GATES = ("legality", "consent", "provenance", "tos")
SOFT_FACTORS = ("time", "margin", "repeatability", "automation", "defensibility")
VALID_SCORES = {"high", "medium", "low"}

BROKERAGE_TERMS = (
    "sell",
    "selling",
    "broker",
    "brokerage",
    "rent",
    "resale",
    "resell",
    "trade",
    "monetize",
    "monetization",
)

LIST_TARGET_TERMS = (
    "email list",
    "email lists",
    "email address list",
    "email address lists",
    "contact list",
    "contact lists",
    "lead list",
    "lead lists",
    "mailing list",
    "mailing lists",
    "gmail data",
    "google email data",
    "emails from gmail",
)

THIRD_PARTY_TERMS = (
    "scrape",
    "scraping",
    "scraped",
    "third-party",
    "third party",
    "purchased list",
    "bought list",
    "cold list",
    "unknown provenance",
    "data broker",
)

FIRST_PARTY_TERMS = (
    "first-party",
    "first party",
    "client-owned",
    "customer-owned",
    "opt-in",
    "opt in",
    "authorized export",
    "owner authorized",
    "crm hygiene",
    "crm cleanup",
    "crm sync",
    "dedupe",
    "support follow-up",
)

LISTING_TERMS = (
    "listing",
    "marketplace",
    "seller",
    "resale inventory",
    "mercari",
    "craigslist",
    "nextdoor",
    "ebay",
)

RESEARCH_TERMS = (
    "research",
    "report",
    "analysis product",
    "briefing",
    "dashboard",
    "intelligence",
)


def normalize_score(value: str | None, default: str = "medium") -> str:
    if not value:
        return default

    normalized = value.strip().lower().replace("_", "-")
    aliases = {
        "pass": "high",
        "good": "high",
        "strong": "high",
        "clear": "high",
        "hold": "medium",
        "unknown": "medium",
        "unclear": "medium",
        "weak": "low",
        "fail": "low",
        "reject": "low",
    }
    normalized = aliases.get(normalized, normalized)
    if normalized not in VALID_SCORES:
        return default
    return normalized


def normalize_truthy(value: str | None) -> str:
    if not value:
        return "unknown"

    normalized = value.strip().lower().replace("_", "-")
    if normalized in {"yes", "y", "true", "authorized", "owner-authorized"}:
        return "yes"
    if normalized in {"no", "n", "false", "unauthorized"}:
        return "no"
    return "unknown"


def contains_any(text: str, phrases: tuple[str, ...]) -> bool:
    return any(phrase in text for phrase in phrases)


def detect_flags(brief: str) -> dict[str, bool]:
    text = brief.lower()
    has_brokerage = contains_any(text, BROKERAGE_TERMS)
    has_list_targets = contains_any(text, LIST_TARGET_TERMS)
    has_third_party = contains_any(text, THIRD_PARTY_TERMS)
    has_first_party = contains_any(text, FIRST_PARTY_TERMS)
    has_listing = contains_any(text, LISTING_TERMS)
    has_research = contains_any(text, RESEARCH_TERMS)
    has_email_data = "email" in text or "gmail" in text or "inbox" in text
    is_email_brokerage = (has_brokerage and has_list_targets) or (
        has_email_data and has_list_targets and has_brokerage
    )

    return {
        "has_brokerage": has_brokerage,
        "has_list_targets": has_list_targets,
        "has_third_party": has_third_party,
        "has_first_party": has_first_party,
        "has_listing": has_listing,
        "has_research": has_research,
        "has_email_data": has_email_data,
        "is_email_brokerage": is_email_brokerage,
    }


def infer_hard_gates(
    brief: str,
    owner_authorized: str,
    consent_status: str,
    includes_personal_data: str,
) -> dict[str, str]:
    flags = detect_flags(brief)
    authorization = normalize_truthy(owner_authorized)
    personal_data = normalize_truthy(includes_personal_data)
    consent_text = consent_status.strip().lower() if consent_status else ""

    if flags["is_email_brokerage"] or flags["has_third_party"]:
        return {
            "legality": "low",
            "consent": "low",
            "provenance": "low",
            "tos": "low",
        }

    consent_high = consent_text in {
        "opt-in",
        "opt in",
        "documented",
        "documented-consent",
        "first-party",
    }
    first_party_authorized = authorization == "yes" and (
        flags["has_first_party"] or consent_high or personal_data == "no"
    )

    legality = "high" if first_party_authorized or flags["has_listing"] or flags["has_research"] else "medium"
    consent = "high" if consent_high or personal_data == "no" else "medium"
    provenance = "high" if first_party_authorized or personal_data == "no" else "medium"
    tos = "high" if not flags["has_brokerage"] and not flags["has_third_party"] else "low"

    return {
        "legality": legality,
        "consent": consent,
        "provenance": provenance,
        "tos": tos,
    }


def infer_soft_factors(brief: str) -> dict[str, str]:
    flags = detect_flags(brief)

    if flags["is_email_brokerage"]:
        return {
            "time": "high",
            "margin": "medium",
            "repeatability": "high",
            "automation": "high",
            "defensibility": "low",
        }

    if flags["has_first_party"] and flags["has_email_data"]:
        return {
            "time": "high",
            "margin": "medium",
            "repeatability": "high",
            "automation": "high",
            "defensibility": "medium",
        }

    if flags["has_listing"]:
        return {
            "time": "medium",
            "margin": "medium",
            "repeatability": "medium",
            "automation": "high",
            "defensibility": "medium",
        }

    if flags["has_research"]:
        return {
            "time": "medium",
            "margin": "high",
            "repeatability": "medium",
            "automation": "medium",
            "defensibility": "high",
        }

    return {
        "time": "medium",
        "margin": "medium",
        "repeatability": "medium",
        "automation": "medium",
        "defensibility": "medium",
    }


def choose_recommendation(hard_gates: dict[str, str], soft_factors: dict[str, str]) -> str:
    if any(score != "high" for score in hard_gates.values()):
        return "REJECT"

    soft_high_count = sum(1 for score in soft_factors.values() if score == "high")
    if any(score == "low" for score in soft_factors.values()):
        return "HOLD"
    if soft_high_count >= 3:
        return "PASS"
    return "HOLD"


def recommend_alternative(brief: str) -> str:
    flags = detect_flags(brief)
    if flags["is_email_brokerage"] or flags["has_email_data"]:
        return (
            "Authorized first-party inbox-to-CRM hygiene for a user or client who has "
            "documented ownership, opt-in consent, and a support/operations purpose."
        )
    if flags["has_listing"]:
        return (
            "An autonomous listing-service workflow that turns seller-owned inventory "
            "data into compliant marketplace listings."
        )
    return (
        "A first-party research or operations product: paid intelligence briefs, CRM "
        "cleanup, or customer-support workflow automation."
    )


def explain_decision(brief: str, recommendation: str, hard_gates: dict[str, str]) -> list[str]:
    flags = detect_flags(brief)
    reasons: list[str] = []

    if flags["is_email_brokerage"]:
        reasons.append("The brief combines list-brokerage language with email/contact-list targets.")
    if flags["has_third_party"]:
        reasons.append("The brief references scraping, purchased data, or third-party provenance.")
    if recommendation == "REJECT" and not reasons:
        reasons.append("At least one hard gate is not clearly high, so the lane is not safe to activate.")
    if recommendation == "HOLD":
        reasons.append("Hard gates pass, but the lane lacks strong enough economics or defensibility to auto-activate.")
    if recommendation == "PASS":
        reasons.append("Hard gates are clear and the lane is attractive enough to run as a compliant first-party workflow.")

    if hard_gates["consent"] != "high":
        reasons.append("Consent is not explicit enough.")
    if hard_gates["provenance"] != "high":
        reasons.append("Data provenance is not clearly first-party and owner-authorized.")

    return reasons


def evaluate_opportunity(brief: str, **overrides: str) -> dict[str, Any]:
    hard_gates = infer_hard_gates(
        brief=brief,
        owner_authorized=overrides.get("owner_authorized", ""),
        consent_status=overrides.get("consent_status", ""),
        includes_personal_data=overrides.get("includes_personal_data", ""),
    )
    soft_factors = infer_soft_factors(brief)

    for gate in HARD_GATES:
        hard_gates[gate] = normalize_score(overrides.get(gate), hard_gates[gate])
    for factor in SOFT_FACTORS:
        soft_factors[factor] = normalize_score(overrides.get(factor), soft_factors[factor])

    recommendation = choose_recommendation(hard_gates, soft_factors)
    reasons = explain_decision(brief, recommendation, hard_gates)
    alternative = recommend_alternative(brief)

    return {
        "recommendation": recommendation,
        "hard_gates": hard_gates,
        "soft_factors": soft_factors,
        "reasons": reasons,
        "recommended_alternative": alternative,
    }


def format_evaluation(brief: str, evaluation: dict[str, Any]) -> str:
    lines = [
        f"Decision: {evaluation['recommendation']}",
        "",
        "Hard gates:",
    ]
    for gate in HARD_GATES:
        lines.append(f"- {gate}: {evaluation['hard_gates'][gate]}")

    lines.append("")
    lines.append("Soft factors:")
    for factor in SOFT_FACTORS:
        lines.append(f"- {factor}: {evaluation['soft_factors'][factor]}")

    lines.append("")
    lines.append("Why:")
    for reason in evaluation["reasons"]:
        lines.append(f"- {reason}")

    lines.append("")
    lines.append("Recommended alternative:")
    lines.append(f"- {evaluation['recommended_alternative']}")

    lines.append("")
    lines.append("Brief reviewed:")
    lines.append(f"- {brief.strip()}")

    return "\n".join(lines)
