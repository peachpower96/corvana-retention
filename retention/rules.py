"""Retention rules table. Sources and sign-off: docs/retention-policy.md."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from retention.dates import add_years
from retention.models import Engagement, Listing


@dataclass(frozen=True)
class RetentionRule:
    listing: Listing
    keep_yrs: int
    source: str


RULES: dict[Listing, RetentionRule] = {
    Listing.US_LISTED: RetentionRule(Listing.US_LISTED, 7, "PCAOB AS 1215"),
    Listing.CA_LISTED: RetentionRule(Listing.CA_LISTED, 5, "CPAB / CAS 230"),
    Listing.PRIVATE: RetentionRule(Listing.PRIVATE, 5, "Corvana QM-12"),
}


def rule_for(engagement: Engagement) -> RetentionRule:
    """Return the retention rule for an engagement, based on the client's listing."""
    return RULES[engagement.listing]


def retention_ends(engagement: Engagement, rule: RetentionRule) -> date | None:
    """Return the first day the engagement's files may be deleted, or None without a close date."""
    if engagement.close_date is None:
        return None
    return add_years(engagement.close_date, rule.keep_yrs)
