# ADR-003: Audit-log line format

- Status: Accepted
- Date: 2026-09-14
- Deciders: Platform EM, Quality (engagement quality reviewer)

## Context

Inspectors asked us to show, for every deleted or purged file, which retention rule allowed it and which member firm owned the engagement. Our audit log lines only had the timestamp, action, engagement and file.

## Decision

Every audit log line, on both platforms, has this format:

```
<ISO timestamp> action=<action> engagement=<id> file=<id> rule_source="<rule source>" firm="<firm name>"
```

- `rule_source` is the `source` of the `RetentionRule` used (for example `PCAOB AS 1215`).
- `firm` is the engagement's member firm (for example `Corvana Canada LLP`).
- Values that can contain spaces are double-quoted.
- Every caller of `write_audit_line()` passes both fields. There is no default.

## Consequences

- Log storage and log retention do not change.
- The US platform adopts the format first. The Canadian platform is listed in `docs/us-ca-divergence.md` until it is ported.
