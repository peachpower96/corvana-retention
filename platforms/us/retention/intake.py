"""Load intake rows into engagements."""

from __future__ import annotations

from collections.abc import Iterable

from platforms.us.retention.parsing import parse_record
from retention.models import Engagement


def load_records(rows: Iterable[dict[str, str]]) -> list[Engagement]:
    return [parse_record(row) for row in rows]
