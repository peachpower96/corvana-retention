import json

from tests.conftest import FIXTURES


def test_current_fixtures_are_schema_v3_and_synthetic() -> None:
    data = json.loads((FIXTURES / "engagements_v3.json").read_text(encoding="utf-8"))
    assert data["schema_version"] == 3
    assert data["synthetic"] is True


def test_legacy_fixture_still_loads(legacy_engagements: list[dict[str, object]]) -> None:
    assert len(legacy_engagements) == 3
