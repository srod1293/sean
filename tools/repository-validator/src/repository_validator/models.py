"""Typed, immutable validator models with deterministic serialization."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from types import MappingProxyType
from typing import Any, Mapping


class Severity(str, Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    BLOCKING = "BLOCKING"


class AggregateState(str, Enum):
    VALID = "valid"
    VALID_WITH_WARNINGS = "valid-with-warnings"
    INVALID = "invalid"
    BLOCKED = "blocked"


class ValidationLayer(str, Enum):
    STRUCTURAL = "structural"
    REGISTRY = "registry"
    REPOSITORY = "repository"
    FAMILY = "family"
    PUBLICATION = "publication"


class CompatibilityMode(str, Enum):
    CURRENT = "current"
    STRICT = "strict"


def _frozen_mapping(values: Mapping[str, Any] | None = None) -> Mapping[str, Any]:
    return MappingProxyType(dict(values or {}))


@dataclass(frozen=True, slots=True)
class AuthorityReference:
    path: str
    section: str | None = None
    governing_id: str | None = None
    expected_version: str | None = None
    owner: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "governing_id": self.governing_id,
            "path": self.path,
            "section": self.section,
            "expected_version": self.expected_version,
            "owner": self.owner,
        }


@dataclass(frozen=True, slots=True)
class Finding:
    code: str
    severity: Severity
    layer: ValidationLayer | None
    message: str
    path: str | None = None
    line: int | None = None
    column: int | None = None
    field: str | None = None
    authority: AuthorityReference | None = None
    remediation: str | None = None
    compatibility_entry_id: str | None = None
    canonical_treatment: Any = None

    def sort_key(self) -> tuple[Any, ...]:
        severity_rank = {
            Severity.BLOCKING: 0,
            Severity.ERROR: 1,
            Severity.WARNING: 2,
            Severity.INFO: 3,
        }[self.severity]
        return (
            self.path or "",
            self.line or 0,
            self.column or 0,
            severity_rank,
            self.code,
            self.field or "",
            self.message,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "severity": self.severity.value,
            "layer": self.layer.value if self.layer else None,
            "path": self.path,
            "line": self.line,
            "column": self.column,
            "field": self.field,
            "message": self.message,
            "authority": self.authority.to_dict() if self.authority else None,
            "remediation": self.remediation,
            "compatibility_entry_id": self.compatibility_entry_id,
            "canonical_treatment": self.canonical_treatment,
        }


@dataclass(frozen=True, slots=True)
class ValidationRequest:
    targets: tuple[str, ...]
    layers: tuple[ValidationLayer, ...] = (
        ValidationLayer.STRUCTURAL,
        ValidationLayer.REGISTRY,
    )
    output_format: str = "console"
    deterministic: bool = True
    compatibility_mode: CompatibilityMode = CompatibilityMode.CURRENT
    repository_root: str | None = None

    def __post_init__(self) -> None:
        if len(self.targets) != 1:
            raise ValueError("Package 2B validates exactly one target.")
        if self.output_format not in {"console", "json"}:
            raise ValueError("output_format must be 'console' or 'json'.")
        if isinstance(self.compatibility_mode, str):
            object.__setattr__(
                self, "compatibility_mode", CompatibilityMode(self.compatibility_mode)
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "targets": list(self.targets),
            "layers": [layer.value for layer in self.layers],
            "output_format": self.output_format,
            "deterministic": self.deterministic,
            "compatibility_mode": self.compatibility_mode.value,
            "repository_root": self.repository_root,
        }


@dataclass(frozen=True, slots=True)
class ValidationContext:
    foundation_only: bool = False
    substantive_rules_installed: bool = True
    capabilities: tuple[str, ...] = ()
    compatibility_mode: CompatibilityMode = CompatibilityMode.CURRENT
    runtime_metadata: Mapping[str, Any] = field(default_factory=_frozen_mapping)

    def __post_init__(self) -> None:
        object.__setattr__(self, "runtime_metadata", _frozen_mapping(self.runtime_metadata))
        if isinstance(self.compatibility_mode, str):
            object.__setattr__(
                self, "compatibility_mode", CompatibilityMode(self.compatibility_mode)
            )

    def to_dict(self, *, include_runtime: bool = False) -> dict[str, Any]:
        data: dict[str, Any] = {
            "foundation_only": self.foundation_only,
            "substantive_rules_installed": self.substantive_rules_installed,
            "capabilities": list(self.capabilities),
            "compatibility_mode": self.compatibility_mode.value,
        }
        if include_runtime:
            data["runtime_metadata"] = dict(self.runtime_metadata)
        return data


@dataclass(frozen=True, slots=True)
class RegistryProjectionMetadata:
    registry_name: str
    schema_version: str
    projection_version: str
    owner: str
    authorities: tuple[ProjectionReference, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "registry_name": self.registry_name,
            "schema_version": self.schema_version,
            "projection_version": self.projection_version,
            "owner": self.owner,
            "authorities": [authority.to_dict() for authority in self.authorities],
        }


@dataclass(frozen=True, slots=True)
class ProjectionReference:
    path: str
    reference_type: str
    section: str | None = None
    governing_id: str | None = None
    expected_version: str | None = None
    owner: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "governing_id": self.governing_id,
            "path": self.path,
            "section": self.section,
            "expected_version": self.expected_version,
            "owner": self.owner,
            "reference_type": self.reference_type,
        }


@dataclass(frozen=True, slots=True)
class ProjectionEnvelope:
    registry_name: str
    schema_version: str
    projection_version: str
    owner: str
    authorities: tuple[ProjectionReference, ...]


@dataclass(frozen=True, slots=True)
class RuleDefinition:
    rule_id: str
    title: str
    classification: str
    layer: str
    severity: str
    authority: tuple[ProjectionReference, ...]
    remediation: str
    package_2a_treatment: str
    release_status: str


@dataclass(frozen=True, slots=True)
class ControlledValue:
    value: str
    meaning: str
    authority_section: str


@dataclass(frozen=True, slots=True)
class RulesProjection:
    envelope: ProjectionEnvelope
    rules: tuple[RuleDefinition, ...]


@dataclass(frozen=True, slots=True)
class ControlledValuesProjection:
    envelope: ProjectionEnvelope
    core_field_order: tuple[str, ...]
    semantic_version_pattern: str
    object_types: tuple[ControlledValue, ...]
    lifecycles: tuple[ControlledValue, ...]


@dataclass(frozen=True, slots=True)
class FamilyScopeArtifact:
    path: str
    classification: str
    authority_id: str | None = None
    expected_version: str | None = None


@dataclass(frozen=True, slots=True)
class ArtifactFamilyProjection:
    envelope: ProjectionEnvelope
    family_id: str
    owner: str
    scope_mode: str
    artifacts: tuple[FamilyScopeArtifact, ...]
    excluded_paths: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class CompatibilityEntry:
    entry_id: str
    kind: str
    evidence_path: str
    scope_paths: tuple[str, ...]
    legacy_form: Any
    canonical_treatment: Any
    policy_authority: ProjectionReference
    rule_id: str
    severity: str
    repository_compatible: str
    repository_validated: str
    owner: str
    removal_authority: str
    exit_criteria_section: str


@dataclass(frozen=True, slots=True)
class CompatibilityProjection:
    envelope: ProjectionEnvelope
    entries: tuple[CompatibilityEntry, ...]


@dataclass(frozen=True, slots=True)
class ConfigurationDiagnostic:
    code: str
    message: str
    projection_path: str | None = None
    data_path: str | None = None
    schema_keyword: str | None = None
    authority: ProjectionReference | None = None
    remediation: str | None = None

    def sort_key(self) -> tuple[str, ...]:
        return (
            self.projection_path or "",
            self.data_path or "",
            self.schema_keyword or "",
            self.code,
            self.message,
        )


@dataclass(frozen=True, slots=True)
class ProjectionSet:
    rules: RulesProjection
    controlled_values: ControlledValuesProjection
    artifact_family: ArtifactFamilyProjection
    compatibility: CompatibilityProjection


@dataclass(frozen=True, slots=True)
class ProjectionLoadResult:
    projection_set: ProjectionSet | None
    diagnostics: tuple[ConfigurationDiagnostic, ...] = ()

    @property
    def valid(self) -> bool:
        return self.projection_set is not None and not self.diagnostics


@dataclass(frozen=True, slots=True)
class RepositoryContext:
    root: Path

    def __post_init__(self) -> None:
        object.__setattr__(self, "root", self.root.resolve())


@dataclass(frozen=True, slots=True)
class ManagedArtifactReference:
    path: str
    family_id: str
    classification: str
    exists: bool


@dataclass(frozen=True, slots=True)
class RepositoryDiscoveryResult:
    context: RepositoryContext | None
    managed_artifacts: tuple[ManagedArtifactReference, ...] = ()
    findings: tuple[Finding, ...] = ()

    @property
    def valid(self) -> bool:
        return self.context is not None and not self.findings


@dataclass(frozen=True, slots=True)
class SourceLocation:
    line: int
    column: int = 1


@dataclass(frozen=True, slots=True)
class ParsedArtifact:
    path: str
    absolute_path: Path
    text: str
    front_matter_text: str | None
    markdown_body: str
    metadata: Mapping[str, Any] = field(default_factory=_frozen_mapping)
    metadata_order: tuple[str, ...] = ()
    field_locations: Mapping[str, SourceLocation] = field(default_factory=_frozen_mapping)
    front_matter_start_line: int | None = None
    markdown_body_start_line: int = 1

    def __post_init__(self) -> None:
        object.__setattr__(self, "metadata", _frozen_mapping(self.metadata))
        object.__setattr__(
            self, "field_locations", _frozen_mapping(self.field_locations)
        )


@dataclass(frozen=True, slots=True)
class CompatibilityMatch:
    entry: CompatibilityEntry
    rule_id: str
    severity: Severity
    message: str
    field: str | None
    line: int | None
    column: int | None


@dataclass(frozen=True, slots=True)
class Readiness:
    repository_compatible: bool | None
    repository_validated: None = None
    repository_validated_status: str = "not-evaluated"

    def to_dict(self) -> dict[str, Any]:
        return {
            "repository_compatible": self.repository_compatible,
            "repository_validated": self.repository_validated,
            "repository_validated_status": self.repository_validated_status,
        }


@dataclass(frozen=True, slots=True)
class ExecutionFailure:
    exit_code: int
    code: str
    message: str

    def to_dict(self) -> dict[str, Any]:
        return {"exit_code": self.exit_code, "code": self.code, "message": self.message}


@dataclass(frozen=True, slots=True)
class ValidationResult:
    schema_version: str
    validator_version: str
    request: ValidationRequest
    aggregate_state: AggregateState
    exit_code: int
    context: ValidationContext
    findings: tuple[Finding, ...] = ()
    layers_completed: tuple[ValidationLayer, ...] = ()
    readiness_claims: tuple[str, ...] = ()
    readiness: Readiness = field(default_factory=lambda: Readiness(None))
    publication_eligibility: None = None

    def __post_init__(self) -> None:
        allowed_exit_codes = {0, 1, 2, 3, 64}
        if self.exit_code not in allowed_exit_codes:
            raise ValueError("exit_code must be one of 0, 1, 2, 3, or 64.")
        if self.exit_code in {3, 64}:
            raise ValueError(
                "exit codes 3 and 64 are execution-level outcomes, not validation results."
            )
        expected = {
            AggregateState.VALID: 0,
            AggregateState.VALID_WITH_WARNINGS: 0,
            AggregateState.INVALID: 1,
            AggregateState.BLOCKED: 2,
        }[self.aggregate_state]
        if self.exit_code != expected:
            raise ValueError(
                f"aggregate_state {self.aggregate_state.value!r} requires exit_code {expected}."
            )

    def ordered_findings(self) -> tuple[Finding, ...]:
        return tuple(sorted(self.findings, key=Finding.sort_key))

    def to_dict(self, *, include_runtime: bool = False) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "validator_version": self.validator_version,
            "request": self.request.to_dict(),
            "aggregate_state": self.aggregate_state.value,
            "exit_code": self.exit_code,
            "process_success": self.exit_code == 0,
            "layers_requested": [layer.value for layer in self.request.layers],
            "layers_completed": [layer.value for layer in self.layers_completed],
            "context": self.context.to_dict(include_runtime=include_runtime),
            "findings": [finding.to_dict() for finding in self.ordered_findings()],
            "counts": {
                severity.value: sum(
                    finding.severity is severity for finding in self.findings
                )
                for severity in Severity
            },
            "readiness_claims": list(self.readiness_claims),
            "readiness": self.readiness.to_dict(),
            "publication_eligibility": self.publication_eligibility,
        }
