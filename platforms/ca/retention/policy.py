"""Rule lookup for the Canadian platform."""

from __future__ import annotations

from retention.models import Engagement, Listing
from retention.rules import RULES, RetentionRule


def rule_for(engagement: Engagement) -> RetentionRule:
    """Engagements audited in Canada follow the Canadian rule unless the client is private."""
    if engagement.audit_country == "CA" and engagement.listing is not Listing.PRIVATE:
        return RULES[Listing.CA_LISTED]
    return RULES[engagement.listing]


def describe(rule: RetentionRule) -> str:
    return f"{rule.keep_yrs} years ({rule.source})"
