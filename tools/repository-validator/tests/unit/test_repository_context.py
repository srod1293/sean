from __future__ import annotations

from dataclasses import replace
from pathlib import Path
import shutil

import pytest

from repository_validator.models import (
    ArtifactFamilyProjection,
    FamilyScopeArtifact,
    ProjectionSet,
    ValidationLayer,
    ValidationRequest,
)
from repository_validator.engine import validate
from repository_validator.registries import ARCHITECTURE_PATHS, REGISTRY_PATHS, load_projection_set
from repository_validator.repository import discover_managed_artifacts


REPO_ROOT = Path(__file__).resolve().parents[4]
SCHEMAS = (
    "registry-projection.schema.json",
    "rules.schema.json",
    "controlled-values.schema.json",
    "artifact-families.schema.json",
    "compatibility.schema.json",
)
AUTHORITIES = (
    *ARCHITECTURE_PATHS,
    "docs/ai-systems/ai-system-specification-standard.md",
    "docs/ai-systems/README.md",
    "tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md",
    "tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md",
)


def _copy_context(tmp_path: Path) -> Path:
    for relative in (
        *REGISTRY_PATHS.values(),
        *(f"tools/repository-validator/schemas/{name}" for name in SCHEMAS),
        *AUTHORITIES,
    ):
        source = REPO_ROOT / relative
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    return tmp_path


def _with_artifacts(
    projections: ProjectionSet, artifacts: tuple[FamilyScopeArtifact, ...]
) -> ProjectionSet:
    family = projections.artifact_family
    return replace(
        projections,
        artifact_family=ArtifactFamilyProjection(
            family.envelope,
            family.family_id,
            family.owner,
            family.scope_mode,
            artifacts,
            family.excluded_paths,
        ),
    )


def test_valid_explicit_root_discovers_registered_artifacts_in_order(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    result = discover_managed_artifacts(root, load_projection_set(root))
    assert result.valid
    assert result.context is not None and result.context.root == root.resolve()
    assert [item.path for item in result.managed_artifacts] == sorted(ARCHITECTURE_PATHS)
    assert all(item.family_id == "architecture" for item in result.managed_artifacts)
    assert all(item.exists for item in result.managed_artifacts)


@pytest.mark.parametrize("root_factory", [lambda tmp: tmp / "missing", lambda tmp: tmp / "file.md"])
def test_unavailable_root_emits_val_ctx_001(tmp_path: Path, root_factory: object) -> None:
    projections = load_projection_set(REPO_ROOT)
    root = root_factory(tmp_path)
    if root.suffix:
        root.write_text("not a directory", encoding="utf-8")
    result = discover_managed_artifacts(root, projections)
    assert result.context is None
    assert [(finding.code, finding.severity.value, finding.layer) for finding in result.findings] == [
        ("VAL-CTX-001", "BLOCKING", ValidationLayer.REPOSITORY)
    ]


def test_missing_explicit_root_does_not_infer_current_working_directory() -> None:
    result = discover_managed_artifacts(None, load_projection_set(REPO_ROOT))
    assert result.context is None
    assert [finding.code for finding in result.findings] == ["VAL-CTX-001"]


def test_deferred_draft_and_unregistered_markdown_are_ignored(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    (root / "docs/architecture/repository-metadata-standard.md").write_text(
        "---\ntitle: Deferred\n---\n", encoding="utf-8"
    )
    (root / "docs/architecture/unregistered.md").write_text(
        "---\ntitle: Looks Managed\nid: ARC-FAKE-001\nobject_type: standard\nstatus: draft\n---\n",
        encoding="utf-8",
    )
    result = discover_managed_artifacts(root, load_projection_set(root))
    paths = {item.path for item in result.managed_artifacts}
    assert "docs/architecture/repository-metadata-standard.md" not in paths
    assert "docs/architecture/unregistered.md" not in paths
    assert not result.findings


def test_registered_missing_path_is_represented_without_finding(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    missing_path = "docs/architecture/01-platform-vision.md"
    projections = load_projection_set(root)
    assert projections.artifact_family is not None

    (root / missing_path).unlink()
    result = discover_managed_artifacts(root, projections)
    missing = [item for item in result.managed_artifacts if item.path == missing_path]
    assert len(missing) == 1 and missing[0].exists is False
    assert not result.findings
    assert not {
        finding.code
        for finding in result.findings
        if finding.code in {"VAL-CTX-001", "VAL-FAM-001", "VAL-FAM-002", "VAL-FAM-101"}
    }


def test_technical_registered_paths_are_excluded_without_policy_registry(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    projections = load_projection_set(root)
    custom = _with_artifacts(
        projections,
        (
            FamilyScopeArtifact("build/generated.md", "policy-authority"),
            FamilyScopeArtifact("docs/architecture/01-platform-vision.md", "supporting-context"),
        ),
    )
    result = discover_managed_artifacts(root, custom)
    assert [item.path for item in result.managed_artifacts] == [
        "docs/architecture/01-platform-vision.md"
    ]
    assert not result.findings


def test_registered_path_resolving_outside_root_is_rejected(tmp_path: Path) -> None:
    root = _copy_context(tmp_path / "root")
    outside = tmp_path / "outside"
    outside.mkdir()
    link = root / "linked"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError) as exc:
        pytest.skip(f"directory symlink unavailable on this platform: {exc}")
    projections = _with_artifacts(
        load_projection_set(root),
        (FamilyScopeArtifact("linked/doc.md", "policy-authority"),),
    )
    result = discover_managed_artifacts(root, projections)
    assert [finding.code for finding in result.findings] == ["VAL-CTX-001"]
    assert result.managed_artifacts == ()


def test_single_file_validation_does_not_run_repository_discovery() -> None:
    fixture = REPO_ROOT / "tools/repository-validator/tests/fixtures/artifacts/package-2b/valid-canonical.md"
    result = validate(ValidationRequest((str(fixture),)))
    assert result.exit_code == 0
    assert ValidationLayer.REPOSITORY not in result.layers_completed
    assert not {finding.code for finding in result.findings if finding.code == "VAL-CTX-001"}
