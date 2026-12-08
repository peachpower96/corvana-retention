import sqlite3
from datetime import date

import pytest

from platforms.ca.retention import purge_job as ca_purge
from platforms.us.retention import purge_job as us_purge
from retention.db import connect


@pytest.fixture
def conn() -> sqlite3.Connection:
    db = connect()
    db.execute(
        "INSERT INTO engagements VALUES ('ENG-1', 'A Co', 'us_listed', 'Corvana US LLP', 'US',"
        " NULL, '2015-01-31')"
    )
    db.executemany(
        "INSERT INTO files (file_id, engagement_id, path) VALUES (?, 'ENG-1', ?)",
        [("F-old", "old.xlsx"), ("F-new", "new.xlsx"), ("F-none", "none.xlsx")],
    )
    db.executemany(
        "INSERT INTO file_events (file_id, event_type, event_at) VALUES (?, 'read', ?)",
        [
            ("F-old", "2015-02-01T10:00:00"),
            ("F-new", "2015-02-01T10:00:00"),
            ("F-new", "2024-06-01T10:00:00"),
        ],
    )
    return db


def test_us_purge_candidates_are_inactive_for_seven_years(conn: sqlite3.Connection) -> None:
    assert us_purge.purge_candidates(conn, "ENG-1", date(2025, 1, 1)) == ["F-old"]


def test_us_files_without_events_are_not_purged(conn: sqlite3.Connection) -> None:
    assert "F-none" not in us_purge.purge_candidates(conn, "ENG-1", date(2040, 1, 1))


def test_us_run_purge_deletes_rows_and_logs(conn: sqlite3.Connection) -> None:
    sink: list[str] = []
    assert us_purge.run_purge(conn, "ENG-1", date(2025, 1, 1), sink) == 1
    remaining = {row[0] for row in conn.execute("SELECT file_id FROM files")}
    assert remaining == {"F-new", "F-none"}
    assert len(sink) == 1
    assert sink[0].endswith('rule_source="PCAOB AS 1215" firm="Corvana US LLP"')


def test_ca_purge_skips_unknown_engagement(conn: sqlite3.Connection) -> None:
    assert ca_purge.purge_candidates(conn, "ENG-missing", date(2025, 1, 1)) == []
