"""Nightly export of the Canadian retention schedule to the reporting share."""

from __future__ import annotations

import csv
import io
from collections.abc import Callable, Iterable

from platforms.ca.retention.policy import describe, rule_for
from retention.models import Engagement

PURGE_AFTER_YEARS = 5

COLUMNS = ["engagement_id", "client", "rule", "retention_years", "purge_after_years"]


def schedule_rows(engagements: Iterable[Engagement]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for engagement in engagements:
        rule = rule_for(engagement)
        rows.append(
            {
                "engagement_id": engagement.engagement_id,
                "client": engagement.client,
                "rule": describe(rule),
                "retention_years": str(rule.keep_yrs),
                "purge_after_years": str(PURGE_AFTER_YEARS),
            }
        )
    return rows


def to_csv(rows: list[dict[str, str]]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def run_nightly_export(engagements: Iterable[Engagement], write: Callable[[str], None]) -> int:
    rows = schedule_rows(engagements)
    write(to_csv(rows))
    return len(rows)
