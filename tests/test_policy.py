from platforms.ca.retention.policy import describe, rule_for
from retention.models import Engagement, Listing
from retention.rules import RULES


def test_ca_private_clients_use_private_rule(by_id: dict[str, Engagement]) -> None:
    assert rule_for(by_id["ENG-CA-2003"]) is RULES[Listing.PRIVATE]


def test_describe_names_years_and_source() -> None:
    assert describe(RULES[Listing.US_LISTED]) == "7 years (PCAOB AS 1215)"
