from pathlib import Path

from repository_validator.compatibility import compatibility_findings
from repository_validator.engine import (
    validate_current_tree_canonical_paths,
    validate_current_tree_duplicate_live_ids,
)
from repository_validator.models import CompatibilityMode
from repository_validator.parsing import parse_artifact
from repository_validator.registries import load_projection_set


ROOT = Path(__file__).resolve().parents[4]
FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "artifacts" / "package-2b"


def _artifact(name: str):
    path = FIXTURES / name
    return parse_artifact(
        "docs/architecture/09-readme-navigation-standard.md",
        path,
        path.read_bytes(),
    )


def test_current_compatibility_uses_only_projected_entries() -> None:
    projections = load_projection_set(ROOT)
    codes = [f.code for f in compatibility_findings(_artifact("legacy-core-order.md"), projections, CompatibilityMode.CURRENT)]
    assert codes == ["VAL-COMPAT-001"]
    codes = [f.code for f in compatibility_findings(_artifact("legacy-object-type.md"), projections, CompatibilityMode.CURRENT)]
    assert codes == ["VAL-REG-002"]
    codes = [f.code for f in compatibility_findings(_artifact("two-part-version.md"), projections, CompatibilityMode.CURRENT)]
    assert codes == ["VAL-VER-002"]


def test_strict_compatibility_replaces_warning() -> None:
    projections = load_projection_set(ROOT)
    findings = compatibility_findings(_artifact("legacy-object-type.md"), projections, CompatibilityMode.STRICT)
    assert [finding.code for finding in findings] == ["VAL-COMPAT-002"]
    assert findings[0].compatibility_entry_id == "architecture-readme-legacy-object-type"


def test_current_tree_checks_preserve_scoped_compatibility_warnings() -> None:
    for validate_tree in (validate_current_tree_duplicate_live_ids, validate_current_tree_canonical_paths):
        result = validate_tree(ROOT)
        assert result.exit_code == 0
        assert {finding.code for finding in result.findings} == {
            "VAL-COMPAT-001", "VAL-REG-002", "VAL-VER-002"
        }
