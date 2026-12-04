from pathlib import Path
import shutil

import pytest

from repository_validator.engine import validate
import repository_validator.engine as engine
from repository_validator.models import (
    AggregateState,
    ProjectionLoadResult,
    ValidationLayer,
    ValidationRequest,
)
from repository_validator.registries import ARCHITECTURE_PATHS, REGISTRY_PATHS, load_projection_set


REPO_ROOT = Path(__file__).resolve().parents[4]
FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "artifacts" / "package-4a"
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


def _write_fixture(root: Path, relative: str, fixture: str) -> None:
    target = root / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(FIXTURES / fixture, target)


def _validate(root: Path, relative: str):
    return validate(ValidationRequest((relative,), repository_root=str(root)))


@pytest.mark.parametrize(
    ("relative", "fixture"),
    [
        ("docs/architecture/03-metadata-standard.md", "valid-architecture-policy-authority.md"),
        ("docs/architecture/01-platform-vision.md", "valid-supporting-context.md"),
        ("docs/architecture/09-readme-navigation-standard.md", "valid-compatibility-evidence.md"),
    ],
)
def test_architecture_classifications_receive_family_validation(
    tmp_path: Path, relative: str, fixture: str
) -> None:
    root = _copy_context(tmp_path)
    if fixture != "valid-architecture-policy-authority.md":
        _write_fixture(root, relative, fixture)
    result = _validate(root, relative)
    assert result.aggregate_state is AggregateState.VALID
    assert ValidationLayer.FAMILY in result.layers_completed
    assert not {finding.code for finding in result.findings} & {
        "VAL-FAM-001",
        "VAL-FAM-002",
        "VAL-FAM-101",
    }


@pytest.mark.parametrize(
    ("fixture", "field"),
    [
        ("missing-owner.md", "owner"),
        ("missing-version.md", "version"),
        ("missing-canonical-path.md", "canonical_path"),
    ],
)
def test_missing_architecture_family_field_emits_val_fam_101(
    tmp_path: Path, fixture: str, field: str
) -> None:
    root = _copy_context(tmp_path)
    relative = "docs/architecture/01-platform-vision.md"
    _write_fixture(root, relative, fixture)
    result = _validate(root, relative)
    assert result.aggregate_state is AggregateState.INVALID
    assert [(finding.code, finding.field) for finding in result.findings] == [
        ("VAL-FAM-101", field)
    ]


def test_multiple_missing_architecture_fields_are_deterministic(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    relative = "docs/architecture/01-platform-vision.md"
    _write_fixture(root, relative, "multiple-missing-family-fields.md")
    result = _validate(root, relative)
    assert [(finding.code, finding.field) for finding in result.ordered_findings()] == [
        ("VAL-FAM-101", "canonical_path"),
        ("VAL-FAM-101", "owner"),
        ("VAL-FAM-101", "version"),
    ]


def test_malformed_yaml_suppresses_family_cascade(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _copy_context(tmp_path)
    projection_set = load_projection_set(root)
    monkeypatch.setattr(
        engine,
        "validate_projection_set",
        lambda _root: ProjectionLoadResult(projection_set),
    )
    relative = "docs/architecture/01-platform-vision.md"
    _write_fixture(root, relative, "malformed-suppresses-family.md")
    result = _validate(root, relative)
    codes = {finding.code for finding in result.findings}
    assert "VAL-YAML-003" in codes
    assert "VAL-FAM-101" not in codes
    assert ValidationLayer.FAMILY not in result.layers_completed


def test_ordinary_non_architecture_file_does_not_emit_unresolved_family(
    tmp_path: Path,
) -> None:
    root = _copy_context(tmp_path)
    relative = "docs/notes/ordinary.md"
    _write_fixture(root, relative, "non-architecture-ordinary.md")
    result = _validate(root, relative)
    codes = {finding.code for finding in result.findings}
    assert "VAL-FAM-001" not in codes
    assert "VAL-FAM-101" not in codes
    assert ValidationLayer.FAMILY not in result.layers_completed


def test_deferred_metadata_draft_is_not_managed_architecture(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    relative = "docs/architecture/repository-metadata-standard.md"
    _write_fixture(root, relative, "missing-owner.md")
    result = _validate(root, relative)
    codes = {finding.code for finding in result.findings}
    assert "VAL-FAM-001" not in codes
    assert "VAL-FAM-101" not in codes
    assert ValidationLayer.FAMILY not in result.layers_completed


def test_val_fam_001_and_002_are_inert_under_current_projection(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    relative = "docs/architecture/01-platform-vision.md"
    _write_fixture(root, relative, "valid-architecture-policy-authority.md")
    result = _validate(root, relative)
    assert "VAL-FAM-001" not in {finding.code for finding in result.findings}
    assert "VAL-FAM-002" not in {finding.code for finding in result.findings}
