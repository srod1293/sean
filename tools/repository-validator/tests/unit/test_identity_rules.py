from __future__ import annotations

from pathlib import Path
import shutil

import pytest

from repository_validator.engine import validate, validate_current_tree_duplicate_live_ids
from repository_validator.models import ManagedArtifactReference, ValidationLayer, ValidationRequest
from repository_validator.registries import ARCHITECTURE_PATHS, REGISTRY_PATHS, load_projection_set
from repository_validator.rules.identity import current_tree_identity_findings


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
SYNTHETIC = ("managed/a.md", "managed/b.md", "managed/c.md")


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


def _artifact(live_id: object, *, title: str = "Artifact", extra: str = "") -> str:
    id_line = "id:" if live_id is None else f"id: {live_id}"
    return (
        "---\n"
        f"title: {title}\n"
        f"{id_line}\n"
        "object_type: standard\n"
        "status: draft\n"
        "owner: Repository Architecture\n"
        'version: "1.0.0"\n'
        "canonical_path: docs/architecture/example.md\n"
        f"{extra}"
        "---\n"
    )


def _write(root: Path, relative: str, text: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _result(root: Path):
    return validate_current_tree_duplicate_live_ids(root)


def _identity_result(root: Path, paths: tuple[str, ...] = SYNTHETIC):
    artifacts = tuple(
        ManagedArtifactReference(
            path=path,
            family_id="architecture",
            classification="policy-authority",
            exists=(root / Path(*path.split("/"))).is_file(),
        )
        for path in paths
    )
    return current_tree_identity_findings(root, artifacts, load_projection_set(REPO_ROOT))


def test_duplicate_pair_emits_one_finding_per_claimant(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, SYNTHETIC[0], _artifact("DUP-001", title="One"))
    _write(root, SYNTHETIC[1], _artifact("DUP-001", title="Two"))
    _write(root, SYNTHETIC[2], _artifact("UNIQUE-001", title="Three"))
    findings = [f for f in _identity_result(root) if f.code == "VAL-ID-004"]
    assert [f.path for f in findings] == sorted(SYNTHETIC[:2])
    assert all(f.field == "id" and f.layer is ValidationLayer.REPOSITORY for f in findings)


def test_duplicate_triple_emits_three_findings(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    for index, path in enumerate(SYNTHETIC):
        _write(root, path, _artifact("DUP-TRIPLE", title=f"Artifact {index}"))
    assert sum(f.code == "VAL-ID-004" for f in _identity_result(root)) == 3


def test_unique_ids_emit_no_duplicate_finding(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    for index, path in enumerate(SYNTHETIC):
        _write(root, path, _artifact(f"UNIQUE-{index}", title=f"Artifact {index}"))
    assert not [f for f in _identity_result(root) if f.code == "VAL-ID-004"]


def test_absent_registered_artifact_does_not_participate(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, SYNTHETIC[0], _artifact("DUP-ABSENT"))
    _write(root, SYNTHETIC[1], _artifact("UNIQUE"))
    assert not [f for f in _identity_result(root) if f.code == "VAL-ID-004"]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("---\ntitle: Bad\nid: [\n---\n", "VAL-YAML-003"),
        ("---\ntitle: Bad\nid: ONE\nid: TWO\n---\n", "VAL-YAML-004"),
        ("---\n- not\n- mapping\n---\n", "VAL-YAML-005"),
        ("No front matter\n", "VAL-YAML-001"),
        (
            "---\n"
            "title: Missing ID\n"
            "object_type: standard\n"
            "status: draft\n"
            "---\n",
            "VAL-META-002",
        ),
        (_artifact('""'), "VAL-META-003"),
        (_artifact("[ONE, TWO]"), "VAL-META-005"),
    ],
)
def test_ineligible_id_shapes_do_not_emit_duplicate_identity_finding(
    tmp_path: Path, text: str, expected: str
) -> None:
    root = _copy_context(tmp_path)
    _write(root, SYNTHETIC[0], text)
    _write(root, SYNTHETIC[1], _artifact("UNIQUE"))
    _write(root, SYNTHETIC[2], _artifact("UNIQUE-2"))
    codes = [f.code for f in _identity_result(root)]
    assert expected in codes
    assert "VAL-ID-004" not in codes


def test_case_and_whitespace_differences_do_not_collide(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, SYNTHETIC[0], _artifact("ABC"))
    _write(root, SYNTHETIC[1], _artifact("abc"))
    _write(root, SYNTHETIC[2], _artifact('" ABC "'))
    assert "VAL-ID-004" not in [f.code for f in _identity_result(root)]


def test_no_first_file_wins_and_order_is_deterministic(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    for path in reversed(SYNTHETIC):
        _write(root, path, _artifact("DUP-DETERMINISTIC"))
    findings = sorted(
        [f for f in _identity_result(root) if f.code == "VAL-ID-004"],
        key=lambda finding: finding.sort_key(),
    )
    assert [f.path for f in findings] == sorted(SYNTHETIC)


def test_single_file_validation_does_not_run_duplicate_tree_validation(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, REGISTERED[0], _artifact("DUP-SINGLE"))
    _write(root, REGISTERED[1], _artifact("DUP-SINGLE"))
    result = validate(ValidationRequest((REGISTERED[0],), repository_root=str(root)))
    assert result.exit_code == 0
    assert ValidationLayer.REPOSITORY not in result.layers_completed
    assert "VAL-ID-004" not in [f.code for f in result.findings]


def test_deferred_draft_is_not_discovered_or_compared(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    deferred = "docs/architecture/repository-metadata-standard.md"
    _write(root, REGISTERED[0], _artifact("DUP-DEFERRED"))
    _write(root, deferred, _artifact("DUP-DEFERRED"))
    result = _result(root)
    assert "VAL-ID-004" not in [f.code for f in result.findings]


def test_no_namespace_ledger_or_new_registry_behavior(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _write(root, SYNTHETIC[0], _artifact("NO-NAMESPACE-CHECK"))
    _write(root, SYNTHETIC[1], _artifact("NO-NAMESPACE-CHECK"))
    _write(root, SYNTHETIC[2], _artifact("UNIQUE"))
    assert sorted({f.code for f in _identity_result(root)}) == ["VAL-ID-004"]
    assert not (root / "tools/repository-validator/registries/namespaces.yaml").exists()
    assert not (root / "tools/repository-validator/registries/id-allocations.yaml").exists()


def test_rule_catalog_contains_only_phase_5b_identity_addition() -> None:
    projections = load_projection_set(REPO_ROOT)
    ids = [rule.rule_id for rule in projections.rules.rules]
    assert len(ids) == 32
    assert "VAL-ID-004" in ids
    assert not {
        "VAL-ID-001",
        "VAL-ID-002",
        "VAL-ID-003",
        "VAL-ID-005",
        "VAL-ID-006",
        "VAL-ID-007",
        "VAL-CTX-002",
    } & set(ids)
