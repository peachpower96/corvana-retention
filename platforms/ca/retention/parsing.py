"""Parse intake records for the Canadian platform."""

from __future__ import annotations

from datetime import date, datetime

from retention.models import Engagement, Listing

_FORMATS = ("%Y-%m-%d", "%m/%d/%Y")


def parse_date(value: str) -> date:
    text = value.strip()
    for fmt in _FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unrecognised date: {value!r}")


def parse_record(raw: dict[str, str]) -> Engagement:
    close = raw.get("close_date", "").strip()
    return Engagement(
        engagement_id=raw["engagement_id"],
        client=raw["client"],
        listing=Listing(raw["listing"]),
        firm=raw.get("firm", "Corvana Canada LLP"),
        audit_country=raw.get("audit_country", "CA"),
        province=raw.get("province") or None,
        close_date=parse_date(close) if close else None,
    )
