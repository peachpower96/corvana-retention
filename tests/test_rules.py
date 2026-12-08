from datetime import date

from retention.dates import add_years
from retention.models import Engagement, Listing
from retention.rules import RULES, retention_ends, rule_for


def test_us_listed_rule_is_seven_years_under_pcaob() -> None:
    rule = RULES[Listing.US_LISTED]
    assert rule.keep_yrs == 7
    assert rule.source == "PCAOB AS 1215"


def test_private_rule_is_five_years() -> None:
    assert RULES[Listing.PRIVATE].keep_yrs == 5


def test_rule_for_uses_client_listing(by_id: dict[str, Engagement]) -> None:
    assert rule_for(by_id["ENG-US-1001"]) is RULES[Listing.US_LISTED]
    assert rule_for(by_id["ENG-US-1003"]) is RULES[Listing.PRIVATE]


def test_retention_ends_adds_rule_years(by_id: dict[str, Engagement]) -> None:
    engagement = by_id["ENG-US-1002"]
    assert retention_ends(engagement, rule_for(engagement)) == date(2028, 12, 31)


def test_retention_ends_is_none_without_close_date(by_id: dict[str, Engagement]) -> None:
    engagement = by_id["ENG-CA-2005"]
    assert retention_ends(engagement, RULES[Listing.PRIVATE]) is None


def test_add_years_moves_leap_day_to_28_february() -> None:
    assert add_years(date(2020, 2, 29), 7) == date(2027, 2, 28)
    assert add_years(date(2020, 2, 29), 4) == date(2024, 2, 29)
