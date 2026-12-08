from platforms.ca.retention.intake import load_records as ca_load
from platforms.us.retention.intake import load_records as us_load

ROWS = [
    {"engagement_id": "ENG-1", "client": "A Co", "listing": "private", "close_date": "2020-01-01"},
    {"engagement_id": "ENG-2", "client": "B Co", "listing": "us_listed", "close_date": ""},
]


def test_us_load_records_parses_every_row() -> None:
    records = us_load(ROWS)
    assert [r.engagement_id for r in records] == ["ENG-1", "ENG-2"]


def test_ca_load_records_sets_canadian_firm() -> None:
    assert {r.firm for r in ca_load(ROWS)} == {"Corvana Canada LLP"}
