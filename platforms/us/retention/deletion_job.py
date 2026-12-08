"""Nightly deletion job: removes engagement files once their retention period has ended."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from datetime import date, datetime, time

from platforms.us.retention.audit_log import write_audit_line
from retention.dates import add_years
from retention.models import Engagement, EngagementFile
from retention.rules import rule_for


def deletion_due(engagement: Engagement) -> date | None:
    """Return the deletion date, or None for engagements without a close date (kept)."""
    if engagement.close_date is None:
        return None
    rule = rule_for(engagement)
    return add_years(engagement.close_date, rule.keep_yrs)


def files_to_delete(
    engagements: Iterable[Engagement], today: date
) -> list[tuple[Engagement, EngagementFile]]:
    due: list[tuple[Engagement, EngagementFile]] = []
    for engagement in engagements:
        due_on = deletion_due(engagement)
        if due_on is not None and due_on <= today:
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
            rule_source=rule_for(engagement).source,
            firm=engagement.firm,
        )
        count += 1
    return count
