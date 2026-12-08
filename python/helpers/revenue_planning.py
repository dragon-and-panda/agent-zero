import json
import re
from typing import Any

TRUTHY = {"1", "true", "yes", "y", "on"}
BROKERAGE_TERMS = {
    "broker",
    "brokerage",
    "buy lists",
    "data broker",
    "list resale",
    "rent lists",
    "resale",
    "resell",
    "sell list",
    "sell lists",
    "sell the list",
    "trade lists",
}
LIST_TARGET_TERMS = {
    "contact list",
    "contact lists",
    "contact database",
    "contacts database",
    "email address list",
    "email addresses",
    "email database",
    "email list",
    "email lists",
    "lead database",
    "lead list",
    "lead lists",
    "prospect list",
    "prospect lists",
}
CONTACT_DATA_TERMS = LIST_TARGET_TERMS | {
    "contact data",
    "contact records",
    "crm import",
    "email addresses",
    "leads",
    "prospects",
}
INBOX_SOURCE_TERMS = {
    "email export",
    "gmail",
    "google workspace",
    "inbox",
    "mailbox",
    "outlook export",
    "thread archive",
}
OUTREACH_TERMS = {
    "blast",
    "bulk email",
    "campaign",
    "cold email",
    "cold outreach",
    "email marketing",
    "outbound",
    "prospecting",
    "sequence",
}
SCRAPED_SOURCE_TERMS = {
    "bought data",
    "bought list",
    "purchased data",
    "purchased list",
    "scrape",
    "scraped",
    "scraper",
    "scraping",
}
SAFE_INTERNAL_TERMS = {
    "account management",
    "crm hygiene",
    "customer support",
    "internal analytics",
    "sales assist",
    "service delivery",
    "support triage",
}


def coerce_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if value is None:
        return False
    return str(value).strip().lower() in TRUTHY


def to_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, (tuple, set)):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str):
        return [part.strip() for part in re.split(r"[\n,;]+", value) if part.strip()]
    return [str(value).strip()]


def normalize_text(*parts: Any) -> str:
    normalized: list[str] = []
    for part in parts:
        if isinstance(part, dict):
            normalized.append(json.dumps(part, sort_keys=True))
        elif isinstance(part, (list, tuple, set)):
            normalized.extend(to_list(part))
        elif part is not None:
            normalized.append(str(part))
    return " ".join(normalized).lower()


def hits(text: str, terms: set[str]) -> list[str]:
    return sorted(term for term in terms if term in text)


def merge_proposal(proposal_json: Any, kwargs: dict[str, Any]) -> dict[str, Any]:
    proposal = dict(kwargs)
    proposal.pop("proposal_json", None)

    if not proposal_json:
        return proposal

    if isinstance(proposal_json, dict):
        merged = dict(proposal_json)
        merged.update(proposal)
        return merged

    if isinstance(proposal_json, str):
        parsed = json.loads(proposal_json)
        if not isinstance(parsed, dict):
            raise ValueError("proposal_json must decode to a JSON object")
        parsed.update(proposal)
        return parsed

    raise ValueError("proposal_json must be empty, a JSON object, or a JSON string")


def evaluate_revenue_lane(proposal: dict[str, Any]) -> dict[str, Any]:
    lane_name = str(proposal.get("lane_name", "")).strip()
    summary = str(proposal.get("summary", "")).strip()
    actions = to_list(proposal.get("actions"))
    data_sources = to_list(proposal.get("data_sources"))
    channels = to_list(proposal.get("channels"))
    audience = str(proposal.get("audience", "")).strip()
    destination = str(proposal.get("destination", "")).strip()
    notes = str(proposal.get("notes", "")).strip()
    consent_basis = str(proposal.get("consent_basis", "")).strip()
    owner_authorized = coerce_bool(proposal.get("owner_authorized"))
    first_party_data = coerce_bool(proposal.get("first_party_data"))

    if not lane_name and not summary:
        return {
            "decision": "HOLD",
            "reason": "Provide at least a lane_name or summary before evaluating the lane.",
            "required_controls": [
                "Describe the workflow clearly.",
                "Name the data sources and destination.",
                "State whether the owner authorized the lane.",
            ],
            "next_steps": ["Clarify the lane, then run revenue_planning again."],
        }

    full_text = normalize_text(
        lane_name,
        summary,
        actions,
        data_sources,
        channels,
        audience,
        destination,
        notes,
        consent_basis,
    )

    brokerage_hits = hits(full_text, BROKERAGE_TERMS)
    list_target_hits = hits(full_text, LIST_TARGET_TERMS)
    contact_hits = hits(full_text, CONTACT_DATA_TERMS)
    inbox_hits = hits(full_text, INBOX_SOURCE_TERMS)
    outreach_hits = hits(full_text, OUTREACH_TERMS)
    scraped_hits = hits(full_text, SCRAPED_SOURCE_TERMS)
    safe_internal_hits = hits(full_text, SAFE_INTERNAL_TERMS)

    contact_data_involved = bool(contact_hits or list_target_hits or inbox_hits)
    consent_supplied = consent_basis.lower() not in {"", "n/a", "na", "none", "unknown"}

    required_controls = [
        "Run instruments/strategy/score.sh before implementation.",
        "Record the decision in docs/programs/agentic_financial_system/journal.md.",
    ]
    next_steps: list[str] = []
    must_not_do: list[str] = []
    reasons: list[str] = []
    decision = "HOLD"

    if brokerage_hits and list_target_hits:
        decision = "REJECT"
        reasons.append("This lane brokers or sells contact lists, which is not an allowed revenue lane.")
        must_not_do.append("Do not sell, rent, broker, trade, or monetize compiled email or contact lists.")

    if decision != "REJECT" and contact_data_involved and not owner_authorized:
        decision = "REJECT"
        reasons.append("Contact or inbox data is involved but owner authorization is missing.")
        must_not_do.append("Do not process private inbox or contact data without owner authorization.")

    if decision != "REJECT" and scraped_hits and contact_data_involved:
        decision = "REJECT"
        reasons.append("The lane relies on scraped or purchased contact data.")
        must_not_do.append("Do not use scraped or purchased contact data for monetization.")

    if decision != "REJECT" and contact_data_involved and not first_party_data:
        decision = "REJECT"
        reasons.append("The lane uses non-first-party contact data.")
        must_not_do.append("Keep contact-based workflows limited to first-party, authorized data.")

    if decision != "REJECT" and outreach_hits and contact_data_involved and not consent_supplied:
        decision = "HOLD"
        reasons.append("Outreach is implied, but the lawful basis or consent path is not documented.")
        required_controls.append("Document the lawful basis, opt-out path, and channel rules before sending outreach.")

    if decision != "REJECT" and contact_data_involved:
        required_controls.extend(
            [
                "Document provenance, retention, and deletion rules for contact or inbox data.",
                "Keep data in approved storage and only for the owner-benefiting workflow.",
            ]
        )

    if decision == "REJECT":
        next_steps.extend(
            [
                "Replace the lane with first-party inbox-to-CRM hygiene, internal analytics, autonomous listing services, or research products.",
                "Keep Gmail and inbox workflows limited to owner-authorized internal use.",
            ]
        )
    elif contact_data_involved:
        if owner_authorized and first_party_data and not outreach_hits:
            decision = "PASS"
            reasons.append("This is a first-party, owner-authorized internal workflow rather than contact-list brokerage.")
            next_steps.extend(
                [
                    "Keep the scope on internal analytics, CRM hygiene, or service delivery.",
                    "Add audit logging before production use.",
                ]
            )
        elif owner_authorized and first_party_data and consent_supplied:
            decision = "PASS"
            reasons.append("The workflow is first-party, owner-authorized, and includes a documented basis for contact use.")
            next_steps.extend(
                [
                    "Validate channel-specific rules before launch.",
                    "Add unsubscribe or opt-out handling where applicable.",
                ]
            )
        else:
            next_steps.append("Narrow the lane to internal-only use until consent and controls are documented.")
    else:
        decision = "PASS"
        reasons.append("No personal-data brokerage or inbox-abuse markers were detected.")
        next_steps.extend(
            [
                "Prototype the lane with small scope.",
                "Use the score instrument to test whether it is attractive enough to prioritize.",
            ]
        )

    if safe_internal_hits:
        next_steps.append("Prefer the compliant internal-service framing that was detected in the proposal.")

    return {
        "decision": decision,
        "reason": " ".join(reasons),
        "detected_flags": {
            "brokerage_terms": brokerage_hits,
            "list_target_terms": list_target_hits,
            "contact_terms": contact_hits,
            "inbox_terms": inbox_hits,
            "outreach_terms": outreach_hits,
            "scraped_source_terms": scraped_hits,
            "internal_service_terms": safe_internal_hits,
            "owner_authorized": owner_authorized,
            "first_party_data": first_party_data,
            "consent_supplied": consent_supplied,
        },
        "must_not_do": must_not_do,
        "required_controls": required_controls,
        "next_steps": next_steps,
        "safe_equivalent": (
            "Use first-party inbox-to-CRM hygiene, internal analytics, autonomous listing services, research products, or automation retainers instead of contact-list resale."
        ),
    }
