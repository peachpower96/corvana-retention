"""Purge job: removes working files with no activity for the retention period."""

from __future__ import annotations

import sqlite3
from datetime import date, datetime, time

from platforms.us.retention.audit_log import write_audit_line
from retention.dates import add_years
from retention.models import Listing
from retention.rules import RULES

RETENTION_YEARS = 7


def purge_candidates(conn: sqlite3.Connection, engagement_id: str, today: date) -> list[str]:
    files = conn.execute(
        "SELECT file_id FROM files WHERE engagement_id = ? ORDER BY file_id", (engagement_id,)
    ).fetchall()
    candidates: list[str] = []
    for (file_id,) in files:
        (last_event,) = conn.execute(
            "SELECT MAX(event_at) FROM file_events WHERE file_id = ?", (file_id,)
        ).fetchone()
        if last_event is None:
            continue
        if add_years(date.fromisoformat(last_event[:10]), RETENTION_YEARS) <= today:
            candidates.append(file_id)
    return candidates


def _rule_source_and_firm(conn: sqlite3.Connection, engagement_id: str) -> tuple[str, str]:
    row = conn.execute(
        "SELECT listing, firm FROM engagements WHERE engagement_id = ?", (engagement_id,)
    ).fetchone()
    if row is None:
        raise LookupError(f"Unknown engagement {engagement_id}")
    listing, firm = row
    return RULES[Listing(listing)].source, str(firm)


def run_purge(conn: sqlite3.Connection, engagement_id: str, today: date, sink: list[str]) -> int:
    when = datetime.combine(today, time(3, 0))
    candidates = purge_candidates(conn, engagement_id, today)
    if not candidates:
        return 0
    rule_source, firm = _rule_source_and_firm(conn, engagement_id)
    for file_id in candidates:
        conn.execute("DELETE FROM files WHERE file_id = ?", (file_id,))
        write_audit_line(
            sink,
            when=when,
            action="purge",
            engagement_id=engagement_id,
            file_id=file_id,
            rule_source=rule_source,
            firm=firm,
        )
    conn.commit()
    return len(candidates)
