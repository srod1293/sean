from __future__ import annotations

from pathlib import Path
import shutil

import pytest

from repository_validator.engine import validate, validate_current_tree_canonical_paths
from repository_validator.models import ValidationLayer, ValidationRequest
from repository_validator.registries import ARCHITECTURE_PATHS, REGISTRY_PATHS, load_projection_set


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
REGISTERED = (
    "docs/architecture/01-platform-vision.md",
    "docs/architecture/09-readme-navigation-standard.md",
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


def _artifact(canonical_path: object, *, live_id: str = "PATH-TEST-001") -> str:
    if canonical_path is None:
        canonical_line = ""
    else:
        canonical_line = f"canonical_path: {canonical_path}\n"
    return (
        "---\n"
        "title: Path Test\n"
        f"id: {live_id}\n"
        "object_type: standard\n"
        "status: draft\n"
        "owner: Repository Architecture\n"
        'version: "1.0.0"\n'
        f"{canonical_line}"
        "---\n"
    )


def _write(root: Path, relative: str, text: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _path_findings(root: Path):
    result = validate_current_tree_canonical_paths(root)
    return [finding for finding in result.findings if finding.code.startswith("VAL-PATH-")]


def test_valid_canonical_path_equal_to_location_emits_no_path_finding(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact(REGISTERED[0]))
    assert _path_findings(root) == []


def test_valid_mismatch_emits_val_path_002_only(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact(REGISTERED[1]))
    findings = _path_findings(root)
    assert [finding.code for finding in findings] == ["VAL-PATH-002"]
    assert findings[0].field == "canonical_path"
    assert findings[0].layer is ValidationLayer.REPOSITORY


@pytest.mark.parametrize(
    "canonical_path",
    [
        "/docs/architecture/01-platform-vision.md",
        "C:/repo/docs/architecture/01-platform-vision.md",
        r"docs\architecture\01-platform-vision.md",
        "~/docs/architecture/01-platform-vision.md",
        "https://example.com/docs/architecture/01-platform-vision.md",
        "../outside.md",
    ],
)
def test_invalid_governed_form_emits_val_path_001_only(
    tmp_path: Path, canonical_path: str
) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact(canonical_path))
    assert [finding.code for finding in _path_findings(root)] == ["VAL-PATH-001"]


@pytest.mark.parametrize(
    "canonical_path",
    [
        "docs/architecture/../architecture/01-platform-vision.md",
        "docs/./architecture/01-platform-vision.md",
        "docs/architecture//01-platform-vision.md",
    ],
)
def test_non_governed_internal_segments_are_not_form_errors(
    tmp_path: Path, canonical_path: str
) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact(canonical_path))
    assert [finding.code for finding in _path_findings(root)] == ["VAL-PATH-002"]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (
            "---\n"
            "title: Path Test\n"
            "id: PATH-TEST-001\n"
            "object_type: standard\n"
            "status: draft\n"
            "owner: Repository Architecture\n"
            'version: "1.0.0"\n'
            "---\n",
            "VAL-FAM-101",
        ),
        (_artifact('""'), "VAL-FAM-101"),
        (_artifact("[docs/architecture/01-platform-vision.md]"), "VAL-FAM-101"),
        ("---\ntitle: Bad\ncanonical_path: [\n---\n", "VAL-YAML-003"),
        ("---\ntitle: Bad\ncanonical_path: one\ncanonical_path: two\n---\n", "VAL-YAML-004"),
        ("---\n- not\n- mapping\n---\n", "VAL-YAML-005"),
    ],
)
def test_ineligible_metadata_shapes_do_not_emit_path_findings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, text: str, expected: str
) -> None:
    root = _copy_context(tmp_path)
    projection_set = load_projection_set(root)

    def valid_projection_set(_root: Path):
        from repository_validator.models import ProjectionLoadResult

        return ProjectionLoadResult(projection_set, ())

    monkeypatch.setattr("repository_validator.engine.validate_projection_set", valid_projection_set)
    _write(root, REGISTERED[0], text)
    result = validate_current_tree_canonical_paths(root)
    assert expected in [finding.code for finding in result.findings]
    assert not [finding for finding in result.findings if finding.code.startswith("VAL-PATH-")]


def test_missing_front_matter_does_not_emit_path_finding(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], "No front matter\n")
    result = validate_current_tree_canonical_paths(root)
    assert "VAL-YAML-001" in [finding.code for finding in result.findings]
    assert _path_findings(root) == []


def test_absent_registered_artifact_does_not_emit_path_finding(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    (root / REGISTERED[0]).unlink()
    assert _path_findings(root) == []


def test_deferred_draft_does_not_participate(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    deferred = "docs/architecture/repository-metadata-standard.md"
    _write(root, deferred, _artifact("/not/valid.md"))
    assert _path_findings(root) == []


def test_case_only_mismatch_uses_exact_equality(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact("docs/architecture/01-Platform-Vision.md"))
    assert [finding.code for finding in _path_findings(root)] == ["VAL-PATH-002"]


def test_single_file_validation_does_not_run_current_tree_path_validation(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact(REGISTERED[1]))
    result = validate(ValidationRequest((REGISTERED[0],), repository_root=str(root)))
    assert ValidationLayer.REPOSITORY not in result.layers_completed
    assert "VAL-PATH-002" not in [finding.code for finding in result.findings]


def test_no_new_registry_or_deferred_scope_behavior(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact(REGISTERED[1]))
    assert [finding.code for finding in _path_findings(root)] == ["VAL-PATH-002"]
    for name in ("namespaces.yaml", "domain-tokens.yaml", "relationships.yaml", "id-allocations.yaml"):
        assert not (root / "tools/repository-validator/registries" / name).exists()


def test_rule_catalog_contains_only_phase_5c_path_additions() -> None:
    projections = load_projection_set(REPO_ROOT)
    ids = {rule.rule_id for rule in projections.rules.rules}
    assert len(ids) == 32
    assert {"VAL-PATH-001", "VAL-PATH-002"} <= ids
    assert not {
        "VAL-PATH-003",
        "VAL-VER-003",
        "VAL-REL-001",
        "VAL-LINK-001",
        "VAL-PUB-001",
    } & ids
