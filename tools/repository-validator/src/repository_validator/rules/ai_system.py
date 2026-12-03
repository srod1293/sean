"""Priority 4B current-tree AI System package validation."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Mapping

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
AIS_ID_PATTERN = re.compile(r"AIS-[A-Z][A-Z0-9]*-[0-9]{3}")
VERSION_ENTRY_FIELDS = {"authority", "specification", "knowledge", "behavior", "source"}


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
    id_claimants: dict[str, dict[Path, list[ParsedArtifact]]] = {}
    package_dirs = tuple(sorted(path for path in systems_root.iterdir() if path.is_dir()))
    for package_dir in package_dirs:
        relative_dir = _relative(root, package_dir)
        readme = package_dir / "README.md"
        if not readme.is_file():
            findings.append(_package_finding(projections, "VAL-AIS-001", relative_dir))
        specs = tuple(sorted(package_dir.glob(f"*{SPEC_SUFFIX}*.md")))
        artifacts = {}
        for spec in specs:
            artifact, spec_findings = _validate_spec(root, spec, projections)
            findings.extend(spec_findings)
            artifacts[spec.name] = artifact
            identifier = artifact.metadata.get("id") if artifact is not None else None
            if isinstance(identifier, str) and AIS_ID_PATTERN.fullmatch(identifier):
                id_claimants.setdefault(identifier, {}).setdefault(package_dir, []).append(artifact)
        findings.extend(_version_authority_findings(root, readme, artifacts, projections))
    for packages in id_claimants.values():
        if len(packages) > 1:
            findings.extend(
                _package_metadata_finding(projections, artifact.path, "id", "AIS ID is claimed by distinct packages.")
                for claimants in packages.values() for artifact in claimants
            )
    return tuple(findings)


def _validate_spec(
    repository_root: Path,
    spec_path: Path,
    projections: ProjectionSet,
) -> tuple[ParsedArtifact | None, tuple[Finding, ...]]:
    relative = _relative(repository_root, spec_path)
    findings: list[Finding] = []
    parsed = None
    decoded_text = ""
    try:
        source = spec_path.read_bytes()
    except OSError:
        return None, (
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
        return None, tuple(findings)
    yaml_failed = any(finding.path == relative and finding.code.startswith("VAL-YAML-") for finding in findings)
    if yaml_failed:
        return None, tuple(findings)
    findings.extend(_package_core_findings(
        parsed, projections, allow_unresolved=parsed.metadata.get("object_type") == "ai-system-specification"
    ))
    findings.extend(registry_findings(parsed, projections))
    findings.extend(_required_family_field_findings(parsed, projections))
    if not _has_blocking_spec_metadata_findings(relative, findings):
        findings.extend(_consistency_findings(repository_root, spec_path, parsed, projections))
    identifier = parsed.metadata.get("id")
    if isinstance(identifier, str) and identifier.strip() and not AIS_ID_PATTERN.fullmatch(identifier):
        findings.append(_package_metadata_finding(projections, relative, "id", "AIS ID has invalid syntax."))
    return parsed, tuple(findings)


def _package_core_findings(
    artifact: ParsedArtifact, projections: ProjectionSet, *, allow_unresolved: bool
) -> tuple[Finding, ...]:
    unresolved = (
        allow_unresolved
        and artifact.metadata.get("id") == ""
        and artifact.metadata.get("status") in ("draft", "review")
    )
    return tuple(
        finding for finding in core_metadata_findings(artifact, projections)
        if not (unresolved and finding.code == "VAL-META-003" and finding.field == "id")
    )


def _version_authority_findings(
    root: Path,
    readme: Path,
    artifacts: Mapping[str, ParsedArtifact | None],
    projections: ProjectionSet,
) -> tuple[Finding, ...]:
    index_path = _relative(root, readme)
    package_path = _relative(root, readme.parent)
    if not artifacts:
        return (_package_finding(projections, "VAL-AIS-002", package_path),)
    if not readme.is_file():
        return (_package_finding(projections, "VAL-AIS-002", package_path),) if len(artifacts) > 1 else ()
    try:
        index = parse_artifact(index_path, readme, readme.read_bytes())
    except (OSError, ParsingError):
        return (_authority_finding(projections, index_path, "Package index front matter is unreadable or invalid."),)
    if index.front_matter_text is None and index.text.splitlines()[:1] == ["---"]:
        return (_authority_finding(projections, index_path, "Package index front matter is unclosed."),)
    if len(artifacts) == 1 and "version_authority" not in index.metadata:
        return ()
    versions = index.metadata.get("version_authority")
    if not isinstance(versions, dict) or not versions:
        return (_authority_finding(projections, index_path, "Explicit version authority is required for multiple specifications."),)

    findings = []
    canonical_count = 0
    referenced = set()
    for version, entry in versions.items():
        if not isinstance(version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
            findings.append(_authority_finding(projections, index_path, "Version authority keys must be three-part versions."))
            continue
        if not isinstance(entry, dict) or set(entry) != VERSION_ENTRY_FIELDS:
            findings.append(_authority_finding(projections, index_path, f"Version {version} must declare authority and all artifact references."))
            continue
        authority = entry["authority"]
        if authority not in ("canonical", "candidate"):
            findings.append(_authority_finding(projections, index_path, f"Version {version} has invalid authority."))
        canonical_count += authority == "canonical"
        name = entry["specification"]
        match = SPEC_PATTERN.fullmatch(name) if isinstance(name, str) else None
        if match is None or match.group("version") != version or name not in artifacts or name in referenced:
            findings.append(_authority_finding(projections, index_path, f"Version {version} must reference its own unique specification in this package."))
            continue
        referenced.add(name)
        artifact = artifacts[name]
        if artifact is not None and authority == "candidate" and artifact.metadata.get("status") != "review":
            findings.append(_package_metadata_finding(projections, artifact.path, "status", "A release candidate must be in review."))
        findings.extend(_version_reference_findings(root, index_path, readme.parent.name, version, entry, projections))
    if canonical_count != 1 or referenced != set(artifacts):
        findings.append(_authority_finding(projections, index_path, "Declare exactly one canonical baseline and cover every specification exactly once."))

    parsed = [artifact for artifact in artifacts.values() if artifact is not None]
    names = {value for artifact in parsed if isinstance(value := artifact.metadata.get("system_name"), str)}
    ids = {value for artifact in parsed if isinstance(value := artifact.metadata.get("id"), str) and value}
    if len(names) > 1 or len(ids) > 1:
        findings.append(_package_metadata_finding(projections, index_path, "version_authority", "Versions of the same package must retain the same system name and assigned AIS ID."))
    return tuple(findings)


def _version_reference_findings(
    root: Path, index_path: str, domain: str, version: str, entry: dict, projections: ProjectionSet
) -> tuple[Finding, ...]:
    findings = []
    for role, route, object_type in (
        ("knowledge", "docs/ai-platforms/knowledge", "reference"),
        ("behavior", "docs/ai-platforms/behavior", "prompt"),
    ):
        reference = entry[role]
        path = _local_markdown_path(root, reference, route)
        if path is None or not path.is_file():
            findings.append(_package_metadata_finding(projections, index_path, role, f"Version {version} must reference an existing {role} Markdown file."))
            continue
        try:
            artifact = parse_artifact(reference, path, path.read_bytes())
        except (OSError, ParsingError):
            findings.append(_package_metadata_finding(projections, index_path, role, f"Version {version} references invalid {role} front matter."))
            continue
        expected = {"domain": domain, "version": version, "object_type": object_type, "canonical_path": reference}
        if any(artifact.metadata.get(key) != value for key, value in expected.items()):
            findings.append(_package_metadata_finding(projections, index_path, role, f"Version {version} references inconsistent {role} metadata."))
        findings.extend(_package_core_findings(artifact, projections, allow_unresolved=artifact.metadata.get("object_type") == object_type))
        findings.extend(registry_findings(artifact, projections))
        if entry["authority"] == "candidate" and artifact.metadata.get("status") != "review":
            findings.append(_package_metadata_finding(projections, artifact.path, "status", "A candidate companion must be in review."))

    source = entry["source"]
    path = _local_markdown_path(root, source.get("path") if isinstance(source, dict) else None, "docs/ai-platforms/prompts")
    if isinstance(source, dict) and set(source) == {"path", "revision"}:
        revision = source["revision"]
        valid = path is not None and entry["authority"] == "canonical" and isinstance(revision, str) and re.fullmatch(r"[0-9a-f]{40}", revision)
    else:
        valid = (
            isinstance(source, dict) and set(source) == {"path"}
            and path is not None and path.is_file() and path.name.endswith(f"-v{version}.md")
        )
    if not valid:
        findings.append(_package_metadata_finding(projections, index_path, "source", f"Version {version} must reference a matching local prompt or a canonical pinned Git source."))
    return tuple(findings)


def _local_markdown_path(root: Path, reference: object, route: str) -> Path | None:
    if not isinstance(reference, str) or not reference.startswith(route + "/") or not reference.endswith(".md"):
        return None
    if any(part in ("", ".", "..") for part in reference.split("/")) or any(
        char in reference for char in "\\:\0"
    ):
        return None
    path = root / reference
    resolved = path.resolve()
    return path if resolved.is_relative_to(root) and resolved.is_relative_to((root / route).resolve()) else None


def _authority_finding(projections: ProjectionSet, path: str, message: str) -> Finding:
    return _finding(projections, "VAL-AIS-002", path=path, field="version_authority", line=None, column=None, message=message)


def _package_metadata_finding(projections: ProjectionSet, path: str, field: str, message: str) -> Finding:
    return _finding(projections, "VAL-AIS-004", path=path, field=field, line=None, column=None, message=message)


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
