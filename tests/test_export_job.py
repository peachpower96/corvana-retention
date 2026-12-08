from platforms.ca.retention.export_job import COLUMNS, run_nightly_export, schedule_rows
from retention.models import Engagement


def test_schedule_rows_have_every_column(engagements: list[Engagement]) -> None:
    rows = schedule_rows(engagements[:2])
    assert all(list(row) == COLUMNS for row in rows)


def test_nightly_export_writes_csv_header(engagements: list[Engagement]) -> None:
    written: list[str] = []
    run_nightly_export(engagements, written.append)
    assert written[0].splitlines()[0] == ",".join(COLUMNS)


def test_nightly_export_returns_row_count(engagements: list[Engagement]) -> None:
    assert run_nightly_export(engagements, lambda _: None) == len(engagements)
