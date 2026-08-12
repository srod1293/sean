"""Core metadata and registry Package 2B rule evaluation."""

from __future__ import annotations

import re
from typing import Any

from ..models import (
    AuthorityReference,
    Finding,
    ParsedArtifact,
    ProjectionReference,
    ProjectionSet,
    Severity,
    SourceLocation,
    ValidationLayer,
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


def _rule(projections: ProjectionSet, rule_id: str):
    for rule in projections.rules.rules:
        if rule.rule_id == rule_id:
            return rule
    raise KeyError(rule_id)


def finding_from_rule(
    projections: ProjectionSet,
    rule_id: str,
    *,
    path: str | None,
    message: str | None = None,
    line: int | None = None,
    column: int | None = None,
    field: str | None = None,
    compatibility_entry_id: str | None = None,
    canonical_treatment: Any = None,
) -> Finding:
    rule = _rule(projections, rule_id)
    severity = Severity(rule.severity) if rule.severity in Severity._value2member_map_ else Severity.ERROR
    return Finding(
        code=rule.rule_id,
        severity=severity,
        layer=_layer(rule.layer),
        message=message or rule.title,
        path=path,
        line=line,
        column=column,
        field=field,
        authority=_authority(rule.authority[0] if rule.authority else None),
        remediation=rule.remediation,
        compatibility_entry_id=compatibility_entry_id,
        canonical_treatment=canonical_treatment,
    )


def _layer(value: str) -> ValidationLayer | None:
    lowered = value.lower()
    if "structural" in lowered or "markdown" in lowered:
        return ValidationLayer.STRUCTURAL
    if "registry" in lowered or "core metadata" in lowered or "compatibility" in lowered:
        return ValidationLayer.REGISTRY
    return None


def _location(artifact: ParsedArtifact, field: str) -> SourceLocation:
    value = artifact.field_locations.get(field)
    if isinstance(value, SourceLocation):
        return value
    return SourceLocation(line=artifact.front_matter_start_line or 1, column=1)


def core_metadata_findings(
    artifact: ParsedArtifact,
    projections: ProjectionSet,
    *,
    suppressed_order: bool = False,
) -> tuple[Finding, ...]:
    findings: list[Finding] = []
    order = projections.controlled_values.core_field_order
    metadata = artifact.metadata
    for field in order:
        location = _location(artifact, field)
        if field not in metadata:
            findings.append(
                finding_from_rule(
                    projections, "VAL-META-002", path=artifact.path,
                    line=location.line, column=location.column, field=field,
                    message=f"Required core field {field!r} is missing.",
                )
            )
            continue
        value = metadata[field]
        if not isinstance(value, str):
            findings.append(
                finding_from_rule(
                    projections, "VAL-META-005", path=artifact.path,
                    line=location.line, column=location.column, field=field,
                    message=f"Universal core field {field!r} must be a scalar string.",
                )
            )
        elif not value.strip():
            findings.append(
                finding_from_rule(
                    projections, "VAL-META-003", path=artifact.path,
                    line=location.line, column=location.column, field=field,
                    message=f"Required core field {field!r} is blank.",
                )
            )
    if not suppressed_order and all(field in metadata for field in order):
        actual = tuple(field for field in artifact.metadata_order if field in order)[: len(order)]
        if actual != order:
            first = actual[0] if actual else order[0]
            location = _location(artifact, first)
            findings.append(
                finding_from_rule(
                    projections, "VAL-META-001", path=artifact.path,
                    line=location.line, column=location.column, field=first,
                    message="Universal core order is invalid.",
                )
            )
    return tuple(findings)


def registry_findings(
    artifact: ParsedArtifact,
    projections: ProjectionSet,
    *,
    suppressed_fields: frozenset[str] = frozenset(),
) -> tuple[Finding, ...]:
    findings: list[Finding] = []
    metadata = artifact.metadata
    object_types = {item.value for item in projections.controlled_values.object_types}
    lifecycles = {item.value for item in projections.controlled_values.lifecycles}
    if "object_type" not in suppressed_fields and isinstance(metadata.get("object_type"), str):
        value = metadata["object_type"]
        if value not in object_types:
            loc = _location(artifact, "object_type")
            findings.append(
                finding_from_rule(
                    projections, "VAL-REG-001", path=artifact.path,
                    line=loc.line, column=loc.column, field="object_type",
                    message="Object type is unsupported.",
                )
            )
    if "status" not in suppressed_fields and isinstance(metadata.get("status"), str):
        value = metadata["status"]
        if value not in lifecycles:
            loc = _location(artifact, "status")
            findings.append(
                finding_from_rule(
                    projections, "VAL-REG-003", path=artifact.path,
                    line=loc.line, column=loc.column, field="status",
                    message="Lifecycle value is unsupported.",
                )
            )
    if "version" not in suppressed_fields and "version" in metadata:
        value = metadata["version"]
        if not isinstance(value, str) or re.fullmatch(projections.controlled_values.semantic_version_pattern, value) is None:
            loc = _location(artifact, "version")
            findings.append(
                finding_from_rule(
                    projections, "VAL-VER-001", path=artifact.path,
                    line=loc.line, column=loc.column, field="version",
                    message="Semantic version is invalid.",
                )
            )
    return tuple(findings)
