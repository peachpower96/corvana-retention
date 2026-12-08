from datetime import datetime

from platforms.us.retention.audit_log import format_line, write_audit_line

WHEN = datetime(2025, 1, 2, 2, 0, 0)
FIELDS = {"rule_source": "PCAOB AS 1215", "firm": "Corvana US LLP"}


def test_us_line_starts_with_timestamp() -> None:
    line = format_line(when=WHEN, action="delete", engagement_id="ENG-1", file_id="F-1", **FIELDS)
    assert line.startswith("2025-01-02T02:00:00 ")


def test_us_line_names_action_engagement_and_file() -> None:
    line = format_line(when=WHEN, action="purge", engagement_id="ENG-1", file_id="F-1", **FIELDS)
    assert "action=purge" in line
    assert "engagement=ENG-1" in line
    assert "file=F-1" in line


def test_us_line_has_rule_source_and_firm() -> None:
    line = format_line(when=WHEN, action="delete", engagement_id="ENG-1", file_id="F-1", **FIELDS)
    assert line.endswith('rule_source="PCAOB AS 1215" firm="Corvana US LLP"')


def test_us_write_appends_to_sink() -> None:
    sink: list[str] = []
    write_audit_line(
        sink, when=WHEN, action="delete", engagement_id="ENG-1", file_id="F-1", **FIELDS
    )
    assert len(sink) == 1
