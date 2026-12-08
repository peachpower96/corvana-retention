"""Date helpers."""

from __future__ import annotations

from datetime import date


def add_years(start: date, years: int) -> date:
    """Add whole years, moving 29 February to 28 February in non-leap years."""
    try:
        return start.replace(year=start.year + years)
    except ValueError:
        return start.replace(year=start.year + years, day=28)
