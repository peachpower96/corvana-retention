"""Audit log lines for file deletions, purges and transfers.

Format: docs/adr/003-audit-log-format.md.
"""

from __future__ import annotations

from datetime import datetime


def format_line(
    *,
    when: datetime,
    action: str,
    engagement_id: str,
    file_id: str,
    rule_source: str,
    firm: str,
) -> str:
    return (
        f"{when.isoformat(timespec='seconds')} action={action} "
        f"engagement={engagement_id} file={file_id} "
        f'rule_source="{rule_source}" firm="{firm}"'
    )


def write_audit_line(
    sink: list[str],
    *,
    when: datetime,
    action: str,
    engagement_id: str,
    file_id: str,
    rule_source: str,
    firm: str,
) -> str:
    line = format_line(
        when=when,
        action=action,
        engagement_id=engagement_id,
        file_id=file_id,
        rule_source=rule_source,
        firm=firm,
    )
    sink.append(line)
    return line
