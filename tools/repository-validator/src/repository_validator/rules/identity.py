"""Phase 5B current-tree duplicate live-ID validation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ..compatibility import compatibility_findings, has_legacy_core_order
from ..models import (
    AuthorityReference,
    CompatibilityMode,
    Finding,
    ManagedArtifactReference,
    ParsedArtifact,
    ProjectionReference,
    ProjectionSet,
    Severity,
    ValidationLayer,
)
from ..parsing import DuplicateKeyError, ParsingError, parse_artifact
from .registry import core_metadata_findings, finding_from_rule
from .structural import front_matter_findings, markdown_fence_findings


@dataclass(frozen=True, slots=True)
class IdentityParticipant:
    path: str
    artifact: ParsedArtifact
    live_id: str


def current_tree_identity_findings(
    repository_root: Path,
    artifacts: tuple[ManagedArtifactReference, ...],
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    """Return parse/core metadata findings plus symmetric duplicate-ID findings."""

    findings: list[Finding] = []
    participants: list[IdentityParticipant] = []
    for artifact in artifacts:
        if not artifact.exists:
            continue
        path = artifact.path
        absolute_path = repository_root / Path(*path.split("/"))
        try:
            source = absolute_path.read_bytes()
        except OSError:
            findings.append(
                finding_from_rule(
                    projections,
                    "VAL-CTX-004",
                    path=path,
                    message="Requested artifact is unreadable.",
                )
            )
            continue
        parsed = None
        decoded_text = ""
        try:
            parsed = parse_artifact(path, absolute_path, source)
            decoded_text = parsed.text
            findings.extend(front_matter_findings(path=path, text=parsed.text, projections=projections))
        except DuplicateKeyError as exc:
            decoded_text = source.decode("utf-8", errors="replace").lstrip("\ufeff")
            findings.extend(
                front_matter_findings(
                    path=path,
                    text=decoded_text,
                    projections=projections,
                    duplicate_location=(exc.line, exc.column),
                )
            )
        except ParsingError as exc:
            try:
                decoded_text = source.decode("utf-8")
            except UnicodeDecodeError:
                decoded_text = ""
            if decoded_text:
                root_error = "Expected a YAML mapping" in str(exc)
                findings.extend(
                    front_matter_findings(
                        path=path,
                        text=decoded_text,
                        projections=projections,
                        parse_error=None if root_error else exc,
                        root_error=root_error,
                    )
                )
            else:
                findings.append(
                    finding_from_rule(
                        projections,
                        "VAL-YAML-003",
                        path=path,
                        line=1,
                        column=1,
                        message="Source is not valid UTF-8.",
                    )
                )
        if decoded_text:
            findings.extend(markdown_fence_findings(path, decoded_text, projections))
        if parsed is None:
            continue
        yaml_failed = any(finding.path == path and finding.code.startswith("VAL-YAML-") for finding in findings)
        if yaml_failed:
            continue
        findings.extend(compatibility_findings(parsed, projections, CompatibilityMode.CURRENT))
        findings.extend(
            core_metadata_findings(
                parsed, projections, suppressed_order=has_legacy_core_order(parsed, projections)
            )
        )
        live_id = parsed.metadata.get("id")
        if isinstance(live_id, str) and live_id != "":
            participants.append(IdentityParticipant(path, parsed, live_id))
    findings.extend(_duplicate_findings(participants, projections))
    return tuple(findings)


def _duplicate_findings(
    participants: list[IdentityParticipant],
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    by_id: dict[str, list[IdentityParticipant]] = {}
    for participant in participants:
        by_id.setdefault(participant.live_id, []).append(participant)
    findings: list[Finding] = []
    for claimants in by_id.values():
        if len(claimants) < 2:
            continue
        for claimant in claimants:
            location = claimant.artifact.field_locations.get("id")
            findings.append(
                Finding(
                    code="VAL-ID-004",
                    severity=Severity.ERROR,
                    layer=ValidationLayer.REPOSITORY,
                    message="Live ID is duplicated",
                    path=claimant.path,
                    line=location.line if location is not None else None,
                    column=location.column if location is not None else None,
                    field="id",
                    authority=_authority(_rule_authority(projections)),
                    remediation="Resolve the duplicate live identity through governed identity review.",
                )
            )
    return tuple(findings)


def _rule_authority(projections: ProjectionSet) -> ProjectionReference | None:
    for rule in projections.rules.rules:
        if rule.rule_id == "VAL-ID-004":
            return rule.authority[0] if rule.authority else None
    return None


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
