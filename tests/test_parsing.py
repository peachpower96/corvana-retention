from datetime import date

import pytest

from platforms.ca.retention import parsing as ca_parsing
from platforms.us.retention import parsing as us_parsing
from retention.models import Listing


def test_us_parses_iso_dates() -> None:
    assert us_parsing.parse_date("2024-04-03") == date(2024, 4, 3)


def test_us_parses_month_first_dates() -> None:
    assert us_parsing.parse_date("04/03/2024") == date(2024, 4, 3)


def test_us_rejects_unknown_dates() -> None:
    with pytest.raises(ValueError):
        us_parsing.parse_date("April 3rd")


def test_us_parse_record_fills_defaults() -> None:
    record = us_parsing.parse_record(
        {
            "engagement_id": "ENG-US-9",
            "client": "Test Co",
            "listing": "us_listed",
            "close_date": "2020-01-31",
        }
    )
    assert record.firm == "Corvana US LLP"
    assert record.audit_country == "US"
    assert record.listing is Listing.US_LISTED
    assert record.close_date == date(2020, 1, 31)


def test_ca_parses_iso_dates() -> None:
    assert ca_parsing.parse_date(" 2023-11-30 ") == date(2023, 11, 30)


def test_ca_blank_close_date_is_none() -> None:
    record = ca_parsing.parse_record(
        {"engagement_id": "ENG-CA-9", "client": "Test Ltd", "listing": "private", "close_date": " "}
    )
    assert record.close_date is None
    assert record.firm == "Corvana Canada LLP"
