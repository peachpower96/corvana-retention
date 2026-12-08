from datetime import date

from platforms.ca.retention import deletion_job as ca_deletion
from platforms.us.retention import deletion_job as us_deletion
from retention.models import Engagement, EngagementFile, Listing


def test_us_deletion_due_is_seven_years_after_close(by_id: dict[str, Engagement]) -> None:
    assert us_deletion.deletion_due(by_id["ENG-US-1001"]) == date(2023, 3, 31)


def test_us_private_deletion_due_is_five_years(by_id: dict[str, Engagement]) -> None:
    assert us_deletion.deletion_due(by_id["ENG-US-1003"]) == date(2023, 6, 30)


def test_us_files_to_delete_only_returns_expired(by_id: dict[str, Engagement]) -> None:
    us = [by_id["ENG-US-1001"], by_id["ENG-US-1002"]]
    due = us_deletion.files_to_delete(us, date(2025, 1, 1))
    assert [f.file_id for _, f in due] == ["F-1001-01", "F-1001-02"]


def test_us_run_deletion_deletes_and_counts(by_id: dict[str, Engagement]) -> None:
    deleted: list[EngagementFile] = []
    sink: list[str] = []
    count = us_deletion.run_deletion([by_id["ENG-US-1001"]], date(2025, 1, 1), sink, deleted.append)
    assert count == 2
    assert [f.file_id for f in deleted] == ["F-1001-01", "F-1001-02"]
    assert all('rule_source="PCAOB AS 1215" firm="Corvana US LLP"' in line for line in sink)


def test_ca_private_deletion_due_is_five_years(by_id: dict[str, Engagement]) -> None:
    assert ca_deletion.deletion_due(by_id["ENG-CA-2003"]) == date(2022, 12, 31)


def test_us_engagement_without_close_date_is_skipped(by_id: dict[str, Engagement]) -> None:
    open_engagement = Engagement(
        engagement_id="ENG-US-1999",
        client="Open Engagement Co",
        listing=Listing.US_LISTED,
        firm="Corvana US LLP",
        audit_country="US",
        files=[EngagementFile("F-1999-01", "workpapers/plan.docx")],
    )
    assert us_deletion.deletion_due(open_engagement) is None
    due = us_deletion.files_to_delete([open_engagement, by_id["ENG-US-1001"]], date(2025, 1, 1))
    assert [f.file_id for _, f in due] == ["F-1001-01", "F-1001-02"]
