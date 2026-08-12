"""Architecture Family Adapter 4A rule evaluation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..models import (
    AuthorityReference,
    FamilyScopeArtifact,
    Finding,
    ParsedArtifact,
    ProjectionReference,
    ProjectionSet,
    Severity,
    SourceLocation,
    ValidationLayer,
)


ARCHITECTURE_REQUIRED_FIELDS = ("owner", "version", "canonical_path")


@dataclass(frozen=True, slots=True)
class FamilyResolution:
    family_id: str
    classification: str
    artifact: FamilyScopeArtifact


def resolve_architecture_family(
    path: str, projections: ProjectionSet
) -> FamilyResolution | None:
    family = projections.artifact_family
    if path in family.excluded_paths:
        return None
    matches = tuple(artifact for artifact in family.artifacts if artifact.path == path)
    if len(matches) != 1 or family.family_id != "architecture":
        return None
    return FamilyResolution(
        family_id=family.family_id,
        classification=matches[0].classification,
        artifact=matches[0],
    )


def architecture_family_findings(
    artifact: ParsedArtifact,
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    if resolve_architecture_family(artifact.path, projections) is None:
        return ()
    findings: list[Finding] = []
    for field in ARCHITECTURE_REQUIRED_FIELDS:
        value = artifact.metadata.get(field)
        if not isinstance(value, str) or not value.strip():
            location = _location(artifact, field)
            findings.append(
                _finding_from_rule(
                    projections,
                    "VAL-FAM-101",
                    path=artifact.path,
                    field=field,
                    line=location.line,
                    column=location.column,
                    message=f"Architecture-family field {field!r} is missing.",
                )
            )
    return tuple(findings)


def _finding_from_rule(
    projections: ProjectionSet,
    rule_id: str,
    *,
    path: str,
    message: str,
    field: str,
    line: int,
    column: int,
) -> Finding:
    rule = next(rule for rule in projections.rules.rules if rule.rule_id == rule_id)
    severity = Severity(rule.severity) if rule.severity in Severity._value2member_map_ else Severity.ERROR
    return Finding(
        code=rule.rule_id,
        severity=severity,
        layer=ValidationLayer.FAMILY,
        message=message,
        path=path,
        line=line,
        column=column,
        field=field,
        authority=_authority(rule.authority[0] if rule.authority else None),
        remediation=rule.remediation,
    )


def _authority(reference: ProjectionReference | None) -> AuthorityReference | None:
    if reference is None:
        return None
    return AuthorityReference(
        path=reference.path,
        section=reference.section,
        governing_id=reference.governing_id,
        expected_version=reference.expected_version,
        owner=reference.owner,
    )


def _location(artifact: ParsedArtifact, field: str) -> SourceLocation:
    value: Any = artifact.field_locations.get(field)
    if isinstance(value, SourceLocation):
        return value
    return SourceLocation(line=artifact.front_matter_start_line or 1, column=1)
