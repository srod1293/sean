"""Priority 4B current-tree AI System package validation."""

from __future__ import annotations

from pathlib import Path
import re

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
from ..parsing import DuplicateKeyError, ParsingError, parse_artifact
from .registry import (
    core_metadata_findings,
    finding_from_rule,
    registry_findings,
)
from .structural import front_matter_findings, markdown_fence_findings


AI_SYSTEM_ROOT = Path("docs/ai-systems")
SPEC_SUFFIX = "-ai-system-specification-v"
SPEC_PATTERN = re.compile(
    r"^(?P<name>[a-z0-9]+(?:-[a-z0-9]+)*)-ai-system-specification-v"
    r"(?P<version>[0-9]+\.[0-9]+\.[0-9]+)\.md$"
)
REQUIRED_AIS_FIELDS = ("owner", "version", "domain", "system_name", "canonical_path")


def current_tree_ai_system_package_findings(
    repository_root: Path,
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    """Validate deterministic AI System package rules for current-tree packages."""

    root = repository_root.resolve()
    systems_root = root / AI_SYSTEM_ROOT
    if not systems_root.is_dir():
        return ()
    findings: list[Finding] = []
    package_dirs = tuple(sorted(path for path in systems_root.iterdir() if path.is_dir()))
    for package_dir in package_dirs:
        relative_dir = _relative(root, package_dir)
        readme = package_dir / "README.md"
        if not readme.is_file():
            findings.append(_package_finding(projections, "VAL-AIS-001", relative_dir))
        specs = tuple(sorted(package_dir.glob(f"*{SPEC_SUFFIX}*.md")))
        if len(specs) != 1:
            findings.append(_package_finding(projections, "VAL-AIS-002", relative_dir))
            continue
        findings.extend(_spec_findings(root, specs[0], projections))
    return tuple(findings)


def _spec_findings(
    repository_root: Path,
    spec_path: Path,
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    relative = _relative(repository_root, spec_path)
    findings: list[Finding] = []
    parsed = None
    decoded_text = ""
    try:
        source = spec_path.read_bytes()
    except OSError:
        return (
            finding_from_rule(
                projections,
                "VAL-CTX-004",
                path=relative,
                message="Requested artifact is unreadable.",
            ),
        )
    try:
        parsed = parse_artifact(relative, spec_path, source)
        decoded_text = parsed.text
        findings.extend(front_matter_findings(path=relative, text=parsed.text, projections=projections))
    except DuplicateKeyError as exc:
        decoded_text = source.decode("utf-8", errors="replace").lstrip("\ufeff")
        findings.extend(
            front_matter_findings(
                path=relative,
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
                    path=relative,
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
                    path=relative,
                    line=1,
                    column=1,
                    message="Source is not valid UTF-8.",
                )
            )
    if decoded_text:
        findings.extend(markdown_fence_findings(relative, decoded_text, projections))
    if parsed is None:
        return tuple(findings)
    yaml_failed = any(finding.path == relative and finding.code.startswith("VAL-YAML-") for finding in findings)
    if yaml_failed:
        return tuple(findings)
    findings.extend(
        finding
        for finding in core_metadata_findings(parsed, projections)
        if not (finding.code == "VAL-META-003" and finding.field == "id")
    )
    findings.extend(registry_findings(parsed, projections))
    findings.extend(_required_family_field_findings(parsed, projections))
    if not _has_blocking_spec_metadata_findings(relative, findings):
        findings.extend(_consistency_findings(repository_root, spec_path, parsed, projections))
    return tuple(findings)


def _required_family_field_findings(
    artifact: ParsedArtifact,
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    findings: list[Finding] = []
    for field in REQUIRED_AIS_FIELDS:
        value = artifact.metadata.get(field)
        if not isinstance(value, str) or not value.strip():
            location = _location(artifact, field)
            findings.append(
                _finding(
                    projections,
                    "VAL-AIS-003",
                    path=artifact.path,
                    field=field,
                    line=location.line,
                    column=location.column,
                    message=f"AI System Specification field {field!r} is missing.",
                )
            )
    if artifact.metadata.get("object_type") != "ai-system-specification":
        location = _location(artifact, "object_type")
        findings.append(
            _finding(
                projections,
                "VAL-AIS-003",
                path=artifact.path,
                field="object_type",
                line=location.line,
                column=location.column,
                message="AI System package specification must use object_type 'ai-system-specification'.",
            )
        )
    return tuple(findings)


def _consistency_findings(
    repository_root: Path,
    spec_path: Path,
    artifact: ParsedArtifact,
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    findings: list[Finding] = []
    relative = _relative(repository_root, spec_path)
    package_domain = spec_path.parent.name
    filename = spec_path.name
    match = SPEC_PATTERN.fullmatch(filename)
    if match is None:
        findings.append(
            _finding(
                projections,
                "VAL-AIS-004",
                path=relative,
                field="canonical_path",
                line=1,
                column=1,
                message="AI System Specification filename does not match the governed naming pattern.",
            )
        )
        return tuple(findings)
    checks = (
        ("domain", artifact.metadata.get("domain"), package_domain),
        ("version", artifact.metadata.get("version"), match.group("version")),
        ("canonical_path", artifact.metadata.get("canonical_path"), relative),
    )
    for field, actual, expected in checks:
        if actual != expected:
            location = _location(artifact, field)
            findings.append(
                _finding(
                    projections,
                    "VAL-AIS-004",
                    path=relative,
                    field=field,
                    line=location.line,
                    column=location.column,
                    message=f"AI System Specification {field!r} does not match package evidence.",
                )
            )
    return tuple(findings)


def _has_blocking_spec_metadata_findings(path: str, findings: list[Finding]) -> bool:
    blocking_codes = {"VAL-YAML", "VAL-META", "VAL-REG", "VAL-VER", "VAL-AIS-003"}
    return any(
        finding.path == path and any(finding.code.startswith(prefix) for prefix in blocking_codes)
        for finding in findings
    )


def _package_finding(projections: ProjectionSet, rule_id: str, path: str) -> Finding:
    return _finding(projections, rule_id, path=path, field=None, line=None, column=None)


def _finding(
    projections: ProjectionSet,
    rule_id: str,
    *,
    path: str,
    field: str | None,
    line: int | None,
    column: int | None,
    message: str | None = None,
) -> Finding:
    rule = next(rule for rule in projections.rules.rules if rule.rule_id == rule_id)
    severity = Severity(rule.severity) if rule.severity in Severity._value2member_map_ else Severity.ERROR
    return Finding(
        code=rule.rule_id,
        severity=severity,
        layer=ValidationLayer.FAMILY if rule_id == "VAL-AIS-003" else ValidationLayer.REPOSITORY,
        message=message or rule.title,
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
    value = artifact.field_locations.get(field)
    if isinstance(value, SourceLocation):
        return value
    return SourceLocation(line=artifact.front_matter_start_line or 1, column=1)


def _relative(root: Path, path: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()
