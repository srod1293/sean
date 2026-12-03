"""Package 2B single-file validation engine."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from . import __version__
from .compatibility import (
    compatibility_findings,
    compatibility_suppressed_fields,
    has_legacy_core_order,
)
from .models import (
    AggregateState,
    CompatibilityMode,
    ExecutionFailure,
    Finding,
    Readiness,
    Severity,
    ValidationContext,
    ValidationLayer,
    ValidationRequest,
    ValidationResult,
)
from .parsing import DuplicateKeyError, ParsingError, parse_artifact
from .registries import validate_projection_set
from .repository import discover_managed_artifacts
from .rules.ai_system import current_tree_ai_system_package_findings
from .rules.family import architecture_family_findings, resolve_architecture_family
from .rules.identity import current_tree_identity_findings
from .rules.paths import current_tree_path_findings
from .rules.registry import core_metadata_findings, finding_from_rule, registry_findings
from .rules.structural import front_matter_findings, markdown_fence_findings

VALIDATOR_CAPABILITIES = (
    "typed-foundation-models",
    "deterministic-console-reporting",
    "deterministic-json-reporting",
    "safe-parser-interfaces",
    "registry-projection-interfaces",
    "single-file-artifact-validation",
    "package-2b-structural-rules",
    "package-2b-registry-rules",
    "package-2b-compatibility-modes",
    "architecture-family-adapter-4a",
    "repository-context-discovery-foundation-5a",
    "current-tree-duplicate-live-id-validation-5b",
    "current-tree-canonical-path-validation-5c",
    "current-tree-ai-system-package-validation-4b",
)


def capabilities() -> dict[str, object]:
    return {
        "validator_version": __version__,
        "foundation_only": False,
        "substantive_rules_installed": True,
        "capabilities": list(VALIDATOR_CAPABILITIES),
        "limitations": [
            "Architecture Family Adapter 4A validates one explicitly requested file only.",
            "Phase 5A provides internal explicit-root managed discovery only.",
            "Phase 5B duplicate live-ID validation is internal/API-level only and exposes no public command.",
            "Phase 5C canonical-path validation is internal/API-level only and exposes no public command.",
            "Priority 4B AI System package validation is internal/API-level only and exposes no public command.",
            "Repository-validated readiness and publication eligibility are not evaluated.",
        ],
    }


def validate(request: ValidationRequest) -> ValidationResult | ExecutionFailure:
    root = Path(request.repository_root or Path.cwd()).resolve()
    projection_result = validate_projection_set(root)
    if not projection_result.valid:
        diagnostics = projection_result.diagnostics
        if any(diagnostic.code == "VAL-CFG-001" for diagnostic in diagnostics):
            return ExecutionFailure(
                3,
                "VAL-CFG-001",
                "Registry or registry-schema configuration is malformed.",
            )
        findings = tuple(_context_finding(diagnostic) for diagnostic in diagnostics)
        return _result(
            request,
            AggregateState.BLOCKED,
            2,
            findings,
            layers_completed=(),
        )
    assert projection_result.projection_set is not None
    projections = projection_result.projection_set
    target_label = request.targets[0]
    target = _resolve_target(root, target_label)
    if target is None or not target.is_file():
        finding = finding_from_rule(
            projections,
            "VAL-CTX-004",
            path=target_label,
            line=None,
            column=None,
            message="Requested artifact is unavailable.",
        )
        return _result(request, AggregateState.BLOCKED, 2, (finding,), layers_completed=())
    relative = target.relative_to(root).as_posix()
    try:
        source = target.read_bytes()
    except OSError:
        finding = finding_from_rule(
            projections,
            "VAL-CTX-004",
            path=relative,
            message="Requested artifact is unreadable.",
        )
        return _result(request, AggregateState.BLOCKED, 2, (finding,), layers_completed=())

    findings: list[Finding] = []
    parsed = None
    decoded_text = ""
    try:
        parsed = parse_artifact(relative, target, source)
        decoded_text = parsed.text
        structural = front_matter_findings(path=relative, text=parsed.text, projections=projections)
        findings.extend(structural)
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
    if parsed is not None and not any(f.code.startswith("VAL-YAML-") for f in findings):
        compatibility = compatibility_findings(parsed, projections, request.compatibility_mode)
        findings.extend(compatibility)
        suppress_order = has_legacy_core_order(parsed, projections)
        findings.extend(
            core_metadata_findings(
                parsed,
                projections,
                suppressed_order=suppress_order,
            )
        )
        findings.extend(
            registry_findings(
                parsed,
                projections,
                suppressed_fields=compatibility_suppressed_fields(parsed, projections),
            )
        )
        findings.extend(architecture_family_findings(parsed, projections))
    aggregate, exit_code = _aggregate(findings)
    completed = (ValidationLayer.STRUCTURAL,)
    if parsed is not None and not any(f.code.startswith("VAL-YAML-") for f in findings):
        completed = (ValidationLayer.STRUCTURAL, ValidationLayer.REGISTRY)
        if resolve_architecture_family(parsed.path, projections) is not None:
            completed = completed + (ValidationLayer.FAMILY,)
    return _result(request, aggregate, exit_code, tuple(findings), layers_completed=completed)


def validate_current_tree_duplicate_live_ids(
    repository_root: str | Path,
) -> ValidationResult | ExecutionFailure:
    """Run bounded Phase 5B duplicate live-ID validation without a public CLI mode."""

    root = Path(repository_root).resolve()
    request = ValidationRequest(
        targets=("<current-tree-live-ids>",),
        layers=(ValidationLayer.REPOSITORY,),
        repository_root=str(root),
    )
    projection_result = validate_projection_set(root)
    if not projection_result.valid:
        diagnostics = projection_result.diagnostics
        if any(diagnostic.code == "VAL-CFG-001" for diagnostic in diagnostics):
            return ExecutionFailure(
                3,
                "VAL-CFG-001",
                "Registry or registry-schema configuration is malformed.",
            )
        findings = tuple(_context_finding(diagnostic) for diagnostic in diagnostics)
        return _result(request, AggregateState.BLOCKED, 2, findings, layers_completed=())
    assert projection_result.projection_set is not None
    projections = projection_result.projection_set
    discovery = discover_managed_artifacts(root, projections)
    if discovery.findings:
        aggregate, exit_code = _aggregate(discovery.findings)
        return _result(
            request,
            aggregate,
            exit_code,
            discovery.findings,
            layers_completed=(),
            readiness=Readiness(None),
        )
    if discovery.context is None:
        return _result(
            request,
            AggregateState.BLOCKED,
            2,
            (),
            layers_completed=(),
            readiness=Readiness(None),
        )
    findings = current_tree_identity_findings(
        discovery.context.root,
        discovery.managed_artifacts,
        projections,
    )
    aggregate, exit_code = _aggregate(findings)
    return _result(
        request,
        aggregate,
        exit_code,
        findings,
        layers_completed=(ValidationLayer.REPOSITORY,),
        readiness=Readiness(None),
    )


def validate_current_tree_canonical_paths(
    repository_root: str | Path,
) -> ValidationResult | ExecutionFailure:
    """Run bounded Phase 5C canonical-path validation without a public CLI mode."""

    root = Path(repository_root).resolve()
    request = ValidationRequest(
        targets=("<current-tree-canonical-paths>",),
        layers=(ValidationLayer.REPOSITORY,),
        repository_root=str(root),
    )
    projection_result = validate_projection_set(root)
    if not projection_result.valid:
        diagnostics = projection_result.diagnostics
        if any(diagnostic.code == "VAL-CFG-001" for diagnostic in diagnostics):
            return ExecutionFailure(
                3,
                "VAL-CFG-001",
                "Registry or registry-schema configuration is malformed.",
            )
        findings = tuple(_context_finding(diagnostic) for diagnostic in diagnostics)
        return _result(request, AggregateState.BLOCKED, 2, findings, layers_completed=())
    assert projection_result.projection_set is not None
    projections = projection_result.projection_set
    discovery = discover_managed_artifacts(root, projections)
    if discovery.findings:
        aggregate, exit_code = _aggregate(discovery.findings)
        return _result(
            request,
            aggregate,
            exit_code,
            discovery.findings,
            layers_completed=(),
            readiness=Readiness(None),
        )
    if discovery.context is None:
        return _result(
            request,
            AggregateState.BLOCKED,
            2,
            (),
            layers_completed=(),
            readiness=Readiness(None),
        )
    findings, parsed = _current_tree_parse_findings(
        discovery.context.root,
        discovery.managed_artifacts,
        projections,
        include_family=True,
    )
    findings = findings + current_tree_path_findings(
        discovery.context.root,
        discovery.managed_artifacts,
        parsed,
        projections,
    )
    aggregate, exit_code = _aggregate(findings)
    return _result(
        request,
        aggregate,
        exit_code,
        findings,
        layers_completed=(ValidationLayer.REPOSITORY,),
        readiness=Readiness(None),
    )


def validate_current_tree_ai_system_packages(
    repository_root: str | Path,
) -> ValidationResult | ExecutionFailure:
    """Run bounded Priority 4B AI System package validation without a public CLI mode."""

    root = Path(repository_root).resolve()
    request = ValidationRequest(
        targets=("<current-tree-ai-system-packages>",),
        layers=(ValidationLayer.REPOSITORY, ValidationLayer.FAMILY),
        repository_root=str(root),
    )
    projection_result = validate_projection_set(root)
    if not projection_result.valid:
        diagnostics = projection_result.diagnostics
        if any(diagnostic.code == "VAL-CFG-001" for diagnostic in diagnostics):
            return ExecutionFailure(
                3,
                "VAL-CFG-001",
                "Registry or registry-schema configuration is malformed.",
            )
        findings = tuple(_context_finding(diagnostic) for diagnostic in diagnostics)
        return _result(request, AggregateState.BLOCKED, 2, findings, layers_completed=())
    assert projection_result.projection_set is not None
    projections = projection_result.projection_set
    findings = current_tree_ai_system_package_findings(root, projections)
    aggregate, exit_code = _aggregate(findings)
    return _result(
        request,
        aggregate,
        exit_code,
        findings,
        layers_completed=(ValidationLayer.REPOSITORY, ValidationLayer.FAMILY),
        readiness=Readiness(None),
    )


def _current_tree_parse_findings(
    repository_root: Path,
    artifacts,
    projections,
    *,
    include_family: bool = False,
) -> tuple[tuple[Finding, ...], tuple[object, ...]]:
    findings: list[Finding] = []
    parsed_artifacts = []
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
        if include_family:
            findings.extend(architecture_family_findings(parsed, projections))
        parsed_artifacts.append(parsed)
    return tuple(findings), tuple(parsed_artifacts)


def _resolve_target(root: Path, target_label: str) -> Path | None:
    target = Path(target_label)
    candidate = target if target.is_absolute() else root / target
    try:
        resolved = candidate.resolve()
        resolved.relative_to(root)
    except (OSError, ValueError):
        return None
    return resolved


def _context_finding(diagnostic) -> Finding:
    severity = Severity.BLOCKING
    authority = None
    if diagnostic.authority is not None:
        from .models import AuthorityReference

        authority = AuthorityReference(
            path=diagnostic.authority.path,
            section=diagnostic.authority.section,
            governing_id=diagnostic.authority.governing_id,
            expected_version=diagnostic.authority.expected_version,
            owner=diagnostic.authority.owner,
        )
    return Finding(
        code=diagnostic.code,
        severity=severity,
        layer=ValidationLayer.REGISTRY,
        message=diagnostic.message,
        path=diagnostic.projection_path,
        authority=authority,
        remediation=diagnostic.remediation,
    )


def _aggregate(findings: Iterable[Finding]) -> tuple[AggregateState, int]:
    values = tuple(findings)
    if any(finding.severity is Severity.BLOCKING for finding in values):
        return AggregateState.BLOCKED, 2
    if any(finding.severity is Severity.ERROR for finding in values):
        return AggregateState.INVALID, 1
    if any(finding.severity is Severity.WARNING for finding in values):
        return AggregateState.VALID_WITH_WARNINGS, 0
    return AggregateState.VALID, 0


def _readiness(findings: tuple[Finding, ...], exit_code: int) -> Readiness:
    if exit_code != 0:
        return Readiness(repository_compatible=False)
    warnings = [finding for finding in findings if finding.severity is Severity.WARNING]
    if not warnings:
        return Readiness(repository_compatible=True)
    permitted = all(finding.compatibility_entry_id for finding in warnings)
    return Readiness(repository_compatible=permitted)


def _result(
    request: ValidationRequest,
    aggregate: AggregateState,
    exit_code: int,
    findings: tuple[Finding, ...],
    *,
    layers_completed: tuple[ValidationLayer, ...],
    readiness: Readiness | None = None,
) -> ValidationResult:
    return ValidationResult(
        schema_version="0.2.0",
        validator_version=__version__,
        request=request,
        aggregate_state=aggregate,
        exit_code=exit_code,
        context=ValidationContext(
            capabilities=VALIDATOR_CAPABILITIES,
            compatibility_mode=request.compatibility_mode,
        ),
        findings=findings,
        layers_completed=layers_completed,
        readiness=readiness or _readiness(findings, exit_code),
        publication_eligibility=None,
    )
