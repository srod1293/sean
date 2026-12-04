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


def _codes(name: str) -> tuple[str, ...]:
    result = validate(ValidationRequest((str(FIXTURES / name),)))
    assert not isinstance(result, object) or hasattr(result, "findings")
    return tuple(finding.code for finding in result.findings)


def test_valid_canonical_artifact() -> None:
    result = validate(ValidationRequest((str(FIXTURES / "valid-canonical.md"),)))
    assert result.aggregate_state is AggregateState.VALID
    assert result.exit_code == 0
    assert result.findings == ()


def test_yaml_structural_rules() -> None:
    assert _codes("missing-opening-delimiter.md") == ("VAL-YAML-001",)
    assert _codes("missing-closing-delimiter.md") == ("VAL-YAML-002",)
    assert _codes("invalid-yaml.md") == ("VAL-YAML-003",)
    assert _codes("duplicate-key.md") == ("VAL-YAML-004",)
    assert _codes("non-mapping-yaml.md") == ("VAL-YAML-005",)


def test_markdown_fence_rule_runs_independently() -> None:
    assert "VAL-MD-001" in _codes("unbalanced-fence.md")


@pytest.mark.parametrize(
    "first_line",
    ["---", " ---", "--- ", " --- ", "\t---", "---\t"],
)
def test_opening_delimiter_is_exact(tmp_path: Path, first_line: str) -> None:
    root = _copy_context(tmp_path)
    result = _validate_temp_artifact(
        root,
        f"{first_line}\ntitle: T\nid: I\nobject_type: standard\nstatus: draft\n---\n",
    )
    codes = {finding.code for finding in result.findings}
    if first_line == "---":
        assert "VAL-YAML-001" not in codes
    else:
        assert codes == {"VAL-YAML-001"}


@pytest.mark.parametrize(
    "closing_line",
    ["---", " ---", "--- ", " --- "],
)
def test_closing_delimiter_is_exact_and_suppresses_core_cascade(
    tmp_path: Path, closing_line: str
) -> None:
    root = _copy_context(tmp_path)
    result = _validate_temp_artifact(
        root,
        f"---\ntitle: T\nid: I\nobject_type: standard\nstatus: draft\n{closing_line}\n",
    )
    codes = {finding.code for finding in result.findings}
    if closing_line == "---":
        assert "VAL-YAML-002" not in codes
    else:
        assert codes == {"VAL-YAML-002"}
        assert "VAL-META-002" not in codes
