"""Shared pytest fixtures. Fixture files live only in tests/fixtures (see docs/testing.md)."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from typing import Any

import pytest

from retention.models import Engagement, EngagementFile, Listing

FIXTURES = Path(__file__).parent / "fixtures"


def _engagement(raw: dict[str, Any]) -> Engagement:
    close = raw.get("close_date")
    return Engagement(
        engagement_id=str(raw["engagement_id"]),
        client=str(raw["client"]),
        listing=Listing(str(raw["listing"])),
        firm=str(raw["firm"]),
        audit_country=str(raw["audit_country"]),
        province=str(raw["province"]) if raw.get("province") else None,
        close_date=date.fromisoformat(str(close)) if close else None,
        files=[EngagementFile(**f) for f in raw.get("files", [])],
    )


def load_fixture(name: str) -> list[Engagement]:
    data = json.loads((FIXTURES / name).read_text(encoding="utf-8"))
    return [_engagement(item) for item in data["engagements"]]


@pytest.fixture
def engagements() -> list[Engagement]:
    return load_fixture("engagements_v3.json")


@pytest.fixture
def by_id(engagements: list[Engagement]) -> dict[str, Engagement]:
    return {e.engagement_id: e for e in engagements}


@pytest.fixture
def legacy_engagements() -> list[dict[str, object]]:
    data = json.loads((FIXTURES / "engagements_2023_v2.json").read_text(encoding="utf-8"))
    return list(data["engagements"])
