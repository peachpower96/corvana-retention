"""Nightly deletion job: removes engagement files once their retention period has ended."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from datetime import date, datetime, time

from platforms.ca.retention.audit_log import write_audit_line
from platforms.ca.retention.policy import rule_for
from retention.dates import add_years
from retention.models import Engagement, EngagementFile


def deletion_due(engagement: Engagement) -> date:
    if engagement.close_date is None:
        raise ValueError(f"{engagement.engagement_id} has no close date")
    rule = rule_for(engagement)
    return add_years(engagement.close_date, rule.keep_yrs)


def files_to_delete(
    engagements: Iterable[Engagement], today: date
) -> list[tuple[Engagement, EngagementFile]]:
    due: list[tuple[Engagement, EngagementFile]] = []
    for engagement in engagements:
        if deletion_due(engagement) <= today:
            due.extend((engagement, file) for file in engagement.files)
    return due


def run_deletion(
    engagements: Iterable[Engagement],
    today: date,
    sink: list[str],
    delete: Callable[[EngagementFile], None],
) -> int:
    when = datetime.combine(today, time(2, 0))
    count = 0
    for engagement, file in files_to_delete(engagements, today):
        delete(file)
        write_audit_line(
            sink,
            when=when,
            action="delete",
            engagement_id=engagement.engagement_id,
            file_id=file.file_id,
        )
        count += 1
    return count
