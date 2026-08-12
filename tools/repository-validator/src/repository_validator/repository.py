"""Explicit repository context and managed-artifact discovery for Phase 5A."""

from __future__ import annotations

from pathlib import Path

from .models import (
    AuthorityReference,
    Finding,
    ManagedArtifactReference,
    ProjectionReference,
    ProjectionSet,
    RepositoryContext,
    RepositoryDiscoveryResult,
    Severity,
    ValidationLayer,
)


TECHNICAL_EXCLUDED_PARTS = frozenset(
    {
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "build",
        "dist",
    }
)


def discover_managed_artifacts(
    repository_root: str | Path | None,
    projections: ProjectionSet,
) -> RepositoryDiscoveryResult:
    context, finding = repository_context(repository_root, projections)
    if finding is not None:
        return RepositoryDiscoveryResult(None, findings=(finding,))
    assert context is not None

    findings: list[Finding] = []
    artifacts: list[ManagedArtifactReference] = []
    family = projections.artifact_family
    excluded = set(family.excluded_paths)
    for artifact in family.artifacts:
        if artifact.path in excluded or _is_technical_path(artifact.path):
            continue
        candidate = _safe_registered_path(context.root, artifact.path)
        if candidate is None:
            findings.append(_context_finding(projections, artifact.path))
            continue
        artifacts.append(
            ManagedArtifactReference(
                path=artifact.path,
                family_id=family.family_id,
                classification=artifact.classification,
                exists=candidate.is_file(),
            )
        )
    return RepositoryDiscoveryResult(
        context,
        tuple(sorted(artifacts, key=lambda item: item.path)),
        tuple(sorted(findings, key=Finding.sort_key)),
    )


def repository_context(
    repository_root: str | Path | None,
    projections: ProjectionSet,
) -> tuple[RepositoryContext | None, Finding | None]:
    if repository_root is None:
        return None, _context_finding(projections, None)
    try:
        root = Path(repository_root).resolve()
    except (OSError, RuntimeError):
        return None, _context_finding(projections, str(repository_root))
    try:
        if not root.is_dir():
            return None, _context_finding(projections, root.as_posix())
    except OSError:
        return None, _context_finding(projections, root.as_posix())
    return RepositoryContext(root), None


def _safe_registered_path(root: Path, relative: str) -> Path | None:
    if not _is_safe_relative_path(relative):
        return None
    candidate = root / Path(*relative.split("/"))
    try:
        current = root
        for part in relative.split("/")[:-1]:
            current = current / part
            if current.exists() and _is_directory_link(current):
                return None
        resolved = candidate.resolve(strict=False)
        resolved.relative_to(root)
    except (OSError, RuntimeError, ValueError):
        return None
    return resolved


def _is_safe_relative_path(relative: str) -> bool:
    path = Path(relative)
    return (
        bool(relative)
        and "\\" not in relative
        and not path.is_absolute()
        and not relative.startswith("//")
        and not _has_windows_drive(relative)
        and all(part not in {"", ".", ".."} for part in relative.split("/"))
    )


def _has_windows_drive(relative: str) -> bool:
    return len(relative) >= 2 and relative[1] == ":" and relative[0].isalpha()


def _is_technical_path(relative: str) -> bool:
    return any(
        part in TECHNICAL_EXCLUDED_PARTS or part.endswith(".egg-info")
        for part in relative.split("/")
    )


def _is_directory_link(path: Path) -> bool:
    try:
        is_junction = getattr(path, "is_junction", lambda: False)
        return path.is_dir() and (path.is_symlink() or is_junction())
    except OSError:
        return True


def _context_finding(projections: ProjectionSet, path: str | None) -> Finding:
    rule = next(rule for rule in projections.rules.rules if rule.rule_id == "VAL-CTX-001")
    return Finding(
        code=rule.rule_id,
        severity=Severity.BLOCKING,
        layer=ValidationLayer.REPOSITORY,
        message=rule.title,
        path=path,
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
