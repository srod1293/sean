"""Phase 5C current-tree canonical-path validation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re

from ..models import (
    AuthorityReference,
    Finding,
    ManagedArtifactReference,
    ParsedArtifact,
    ProjectionReference,
    ProjectionSet,
    Severity,
    ValidationLayer,
)


_URI_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


@dataclass(frozen=True, slots=True)
class CanonicalPathParticipant:
    path: str
    artifact: ParsedArtifact
    canonical_path: str


def current_tree_path_findings(
    repository_root: Path,
    artifacts: tuple[ManagedArtifactReference, ...],
    parsed_artifacts: tuple[ParsedArtifact, ...],
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    """Return canonical-path form and exact-location findings."""

    by_path = {artifact.path: artifact for artifact in artifacts if artifact.exists}
    findings: list[Finding] = []
    for parsed in parsed_artifacts:
        if parsed.path not in by_path:
            continue
        canonical_path = parsed.metadata.get("canonical_path")
        if not isinstance(canonical_path, str) or canonical_path == "":
            continue
        participant = CanonicalPathParticipant(parsed.path, parsed, canonical_path)
        if not _has_valid_canonical_path_form(repository_root, canonical_path):
            findings.append(_finding(projections, "VAL-PATH-001", participant))
            continue
        if canonical_path != parsed.path:
            findings.append(_finding(projections, "VAL-PATH-002", participant))
    return tuple(findings)


def _has_valid_canonical_path_form(repository_root: Path, value: str) -> bool:
    if (
        value.startswith("/")
        or value.startswith("~")
        or "\\" in value
        or _URI_SCHEME.match(value)
    ):
        return False
    try:
        candidate = repository_root / Path(*value.split("/"))
        candidate.resolve(strict=False).relative_to(repository_root.resolve())
    except (OSError, RuntimeError, ValueError):
        return False
    return True


def _finding(
    projections: ProjectionSet,
    rule_id: str,
    participant: CanonicalPathParticipant,
) -> Finding:
    rule = next(rule for rule in projections.rules.rules if rule.rule_id == rule_id)
    location = participant.artifact.field_locations.get("canonical_path")
    return Finding(
        code=rule.rule_id,
        severity=Severity.ERROR,
        layer=ValidationLayer.REPOSITORY,
        message=rule.title,
        path=participant.path,
        line=location.line if location is not None else None,
        column=location.column if location is not None else None,
        field="canonical_path",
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
