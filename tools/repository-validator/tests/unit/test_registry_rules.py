from pathlib import Path
import shutil

import pytest

from repository_validator.engine import validate
from repository_validator.models import AggregateState, ValidationRequest
from repository_validator.registries import ARCHITECTURE_PATHS, REGISTRY_PATHS


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "artifacts" / "package-2b"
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


def _validate_temp_artifact(root: Path, text: str):
    target = root / "docs" / "architecture" / "package-2b-test.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return validate(
        ValidationRequest(
            ("docs/architecture/package-2b-test.md",),
            repository_root=str(root),
        )
    )


def _result(name: str):
    return validate(ValidationRequest((str(FIXTURES / name),)))


def test_core_metadata_rules() -> None:
    assert "VAL-META-002" in {f.code for f in _result("missing-core-field.md").findings}
    assert "VAL-META-003" in {f.code for f in _result("blank-required-field.md").findings}
    assert "VAL-META-005" in {f.code for f in _result("invalid-core-type.md").findings}


def test_registry_rules_are_projection_driven() -> None:
    assert "VAL-REG-001" in {f.code for f in _result("unsupported-object-type.md").findings}
    lifecycle = _result("unsupported-lifecycle.md")
    assert "VAL-REG-003" in {f.code for f in lifecycle.findings}
    assert "VAL-REG-004" not in {f.code for f in lifecycle.findings}


def test_version_rules() -> None:
    assert _result("canonical-version.md").aggregate_state is AggregateState.VALID
    assert "VAL-VER-001" in {f.code for f in _result("invalid-version.md").findings}


@pytest.mark.parametrize(
    "yaml_value",
    ["1", "1.2", "true", "null", "[1, 2, 3]"],
)
def test_present_non_string_versions_are_invalid(tmp_path: Path, yaml_value: str) -> None:
    root = _copy_context(tmp_path)
    result = _validate_temp_artifact(
        root,
        "---\ntitle: T\nid: I\nobject_type: standard\nstatus: draft\n"
        f"version: {yaml_value}\n---\n",
    )
    assert "VAL-VER-001" in {finding.code for finding in result.findings}


@pytest.mark.parametrize(
    ("version", "expected"),
    [
        ("1.2", "VAL-VER-001"),
        ("1.2.3", None),
        ("1.2.3.4", "VAL-VER-001"),
        ("v1.2.3", "VAL-VER-001"),
    ],
)
def test_quoted_version_forms(tmp_path: Path, version: str, expected: str | None) -> None:
    root = _copy_context(tmp_path)
    result = _validate_temp_artifact(
        root,
        "---\ntitle: T\nid: I\nobject_type: standard\nstatus: draft\n"
        f"version: \"{version}\"\n---\n",
    )
    codes = {finding.code for finding in result.findings}
    if expected is None:
        assert codes == set()
    else:
        assert expected in codes
