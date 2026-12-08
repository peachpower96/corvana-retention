"""Engagement records shared by both platforms. All data in this repo is synthetic."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import StrEnum


class Listing(StrEnum):
    US_LISTED = "us_listed"
    CA_LISTED = "ca_listed"
    PRIVATE = "private"


@dataclass(frozen=True)
class EngagementFile:
    file_id: str
    path: str
    size_bytes: int = 0


@dataclass
class Engagement:
    engagement_id: str
    client: str
    listing: Listing
    firm: str
    audit_country: str
    province: str | None = None
    close_date: date | None = None
    files: list[EngagementFile] = field(default_factory=list)
