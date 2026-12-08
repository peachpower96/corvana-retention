"""Quebec transfer check (Law 25): Quebec client files leave Quebec only after a privacy
impact assessment."""

from __future__ import annotations

from datetime import datetime

from platforms.ca.retention.audit_log import write_audit_line
from retention.models import Engagement


def can_transfer(
    engagement: Engagement, destination_province: str, *, privacy_assessment_done: bool
) -> bool:
    if engagement.province != "QC":
        return True
    if destination_province == "QC":
        return True
    return privacy_assessment_done


def transfer(
    engagement: Engagement,
    destination_province: str,
    *,
    privacy_assessment_done: bool,
    sink: list[str],
    when: datetime,
) -> bool:
    allowed = can_transfer(
        engagement, destination_province, privacy_assessment_done=privacy_assessment_done
    )
    action = "transfer" if allowed else "transfer_blocked"
    for file in engagement.files:
        write_audit_line(
            sink,
            when=when,
            action=action,
            engagement_id=engagement.engagement_id,
            file_id=file.file_id,
        )
    return allowed
