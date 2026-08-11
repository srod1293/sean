"""Scoped Package 2B compatibility execution."""

from __future__ import annotations

from .models import CompatibilityMode, Finding, ParsedArtifact, ProjectionSet, Severity
from .rules.registry import finding_from_rule


def _entry(projections: ProjectionSet, kind: str):
    matches = [entry for entry in projections.compatibility.entries if entry.kind == kind]
    return matches[0] if matches else None


def _in_scope(artifact: ParsedArtifact, scope_paths: tuple[str, ...]) -> bool:
    return artifact.path in scope_paths


def compatibility_findings(
    artifact: ParsedArtifact,
    projections: ProjectionSet,
    mode: CompatibilityMode,
) -> tuple[Finding, ...]:
    findings: list[Finding] = []
    order_entry = _entry(projections, "core-field-order")
    object_entry = _entry(projections, "object-type")
    version_entry = _entry(projections, "version")
    if (
        order_entry is not None
        and _in_scope(artifact, order_entry.scope_paths)
        and artifact.metadata_order[:4] == order_entry.legacy_form
    ):
        findings.append(_compatibility_finding(artifact, projections, order_entry, mode, "title"))
    if (
        object_entry is not None
        and _in_scope(artifact, object_entry.scope_paths)
        and artifact.metadata.get("object_type") == object_entry.legacy_form
    ):
        findings.append(_compatibility_finding(artifact, projections, object_entry, mode, "object_type"))
    if (
        version_entry is not None
        and _in_scope(artifact, version_entry.scope_paths)
        and artifact.metadata.get("version") == version_entry.legacy_form
    ):
        findings.append(_compatibility_finding(artifact, projections, version_entry, mode, "version"))
    return tuple(findings)


def compatibility_suppressed_fields(
    artifact: ParsedArtifact, projections: ProjectionSet
) -> frozenset[str]:
    fields: set[str] = set()
    for finding in compatibility_findings(artifact, projections, CompatibilityMode.CURRENT):
        if finding.field == "object_type":
            fields.add("object_type")
        if finding.field == "version":
            fields.add("version")
    return frozenset(fields)


def has_legacy_core_order(artifact: ParsedArtifact, projections: ProjectionSet) -> bool:
    entry = _entry(projections, "core-field-order")
    return bool(
        entry is not None
        and _in_scope(artifact, entry.scope_paths)
        and artifact.metadata_order[:4] == entry.legacy_form
    )


def _compatibility_finding(artifact, projections, entry, mode, field):
    location = artifact.field_locations.get(field)
    line = location.line if location else artifact.front_matter_start_line
    column = location.column if location else 1
    if mode is CompatibilityMode.STRICT:
        return finding_from_rule(
            projections,
            "VAL-COMPAT-002",
            path=artifact.path,
            line=line,
            column=column,
            field=field,
            message="Strict mode rejects a warning-only legacy form.",
            compatibility_entry_id=entry.entry_id,
            canonical_treatment=entry.canonical_treatment,
        )
    return finding_from_rule(
        projections,
        entry.rule_id,
        path=artifact.path,
        line=line,
        column=column,
        field=field,
        message=f"{entry.entry_id} is accepted through current compatibility.",
        compatibility_entry_id=entry.entry_id,
        canonical_treatment=entry.canonical_treatment,
    )
