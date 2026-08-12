"""Structural Package 2B rule evaluation."""

from __future__ import annotations

from .registry import finding_from_rule
from ..models import Finding, ProjectionSet, Severity, ValidationLayer
from ..parsing import is_front_matter_delimiter


def front_matter_findings(
    *,
    path: str,
    text: str,
    projections: ProjectionSet,
    parse_error: Exception | None = None,
    duplicate_location: tuple[int | None, int | None] | None = None,
    root_error: bool = False,
) -> tuple[Finding, ...]:
    lines = text.splitlines()
    findings: list[Finding] = []
    if not lines or not is_front_matter_delimiter(lines[0]):
        findings.append(
            finding_from_rule(
                projections,
                "VAL-YAML-001",
                path=path,
                line=1,
                column=1,
                message="YAML opening delimiter is not line 1.",
            )
        )
        return tuple(findings)
    closing_line = next((index for index, line in enumerate(lines[1:], start=2) if is_front_matter_delimiter(line)), None)
    if closing_line is None:
        findings.append(
            finding_from_rule(
                projections,
                "VAL-YAML-002",
                path=path,
                line=len(lines) or 1,
                column=1,
                message="YAML closing delimiter is missing.",
            )
        )
        return tuple(findings)
    if duplicate_location is not None:
        line, column = duplicate_location
        findings.append(
            finding_from_rule(
                projections,
                "VAL-YAML-004",
                path=path,
                line=(line + 1) if line is not None else 2,
                column=column or 1,
                message="YAML key is duplicated.",
            )
        )
        return tuple(findings)
    if parse_error is not None:
        findings.append(
            finding_from_rule(
                projections,
                "VAL-YAML-003",
                path=path,
                line=2,
                column=1,
                message="YAML is malformed.",
            )
        )
        return tuple(findings)
    if root_error:
        findings.append(
            finding_from_rule(
                projections,
                "VAL-YAML-005",
                path=path,
                line=2,
                column=1,
                message="YAML front matter root is not a mapping.",
            )
        )
    return tuple(findings)


def markdown_fence_findings(path: str, text: str, projections: ProjectionSet) -> tuple[Finding, ...]:
    fence: tuple[str, int] | None = None
    for line_number, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        marker = "```" if stripped.startswith("```") else "~~~" if stripped.startswith("~~~") else None
        if marker is None:
            continue
        if fence is None:
            fence = (marker, line_number)
        elif fence[0] == marker:
            fence = None
    if fence is None:
        return ()
    return (
        finding_from_rule(
            projections,
            "VAL-MD-001",
            path=path,
            line=fence[1],
            column=1,
            message="Markdown fence is unbalanced.",
        ),
    )


def severity_from_rule(projections: ProjectionSet, rule_id: str) -> Severity:
    for rule in projections.rules.rules:
        if rule.rule_id == rule_id and rule.severity in Severity._value2member_map_:
            return Severity(rule.severity)
    return Severity.ERROR
