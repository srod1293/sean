from __future__ import annotations

from pathlib import Path
import shutil

from repository_validator.engine import validate_current_tree_ai_system_packages
from repository_validator.models import AggregateState, ValidationLayer
from repository_validator.registries import ARCHITECTURE_PATHS, REGISTRY_PATHS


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
    "phase-4-workstream-3-validator-modernization-decision-log.md",
    "phase-4-workstream-3-validator-modernization-implementation-specification.md",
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


def _spec(
    domain: str,
    *,
    name: str | None = None,
    version: str = "1.0.0",
    canonical_path: str | None = None,
    object_type: str = "ai-system-specification",
    live_id: str | None = None,
    extra: str = "",
) -> str:
    system_name = name or domain.replace("-", " ").title()
    slug = name.lower().replace(" ", "-") if name else domain
    path = canonical_path or f"docs/ai-systems/{domain}/{slug}-ai-system-specification-v{version}.md"
    id_line = "id:" if live_id is None else f"id: {live_id}"
    return (
        "---\n"
        f"title: {system_name} AI System Specification\n"
        f"{id_line}\n"
        f"object_type: {object_type}\n"
        "status: review\n"
        "owner: Repository Architecture\n"
        f'version: "{version}"\n'
        f"domain: {domain}\n"
        f"system_name: {system_name}\n"
        f"canonical_path: {path}\n"
        f"{extra}"
        "---\n"
        f"\n# {system_name} AI System Specification\n"
    )


def _write(root: Path, relative: str, text: str) -> None:
    target = root / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def _valid_package(root: Path, domain: str = "example-system") -> str:
    name = domain.replace("-", " ").title()
    spec_name = f"{domain}-ai-system-specification-v1.0.0.md"
    _write(root, f"docs/ai-systems/{domain}/README.md", f"# {name}\n")
    _write(root, f"docs/ai-systems/{domain}/{spec_name}", _spec(domain, name=name))
    return f"docs/ai-systems/{domain}/{spec_name}"


def _codes(root: Path) -> list[str]:
    result = validate_current_tree_ai_system_packages(root)
    return [finding.code for finding in result.ordered_findings()]


def test_current_repository_ai_system_packages_are_valid() -> None:
    result = validate_current_tree_ai_system_packages(REPO_ROOT)
    assert result.aggregate_state is AggregateState.VALID
    assert result.findings == ()
    assert ValidationLayer.REPOSITORY in result.layers_completed
    assert ValidationLayer.FAMILY in result.layers_completed


def test_valid_package_with_unresolved_id_is_allowed(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _valid_package(root)
    assert _codes(root) == []


def test_missing_package_readme_emits_val_ais_001(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    spec = _valid_package(root)
    (root / "docs/ai-systems/example-system/README.md").unlink()
    assert _codes(root) == ["VAL-AIS-001"]
    assert spec.endswith("v1.0.0.md")


def test_missing_or_duplicate_spec_emits_val_ais_002(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    spec = Path(_valid_package(root))
    (root / spec).unlink()
    assert _codes(root) == []

    _write(root, "docs/ai-systems/example-system/a-ai-system-specification-v1.0.0.md", _spec("example-system", name="A"))
    _write(root, "docs/ai-systems/example-system/b-ai-system-specification-v1.0.0.md", _spec("example-system", name="B"))
    assert _codes(root) == ["VAL-AIS-002"]


def test_missing_required_family_metadata_emits_val_ais_003(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _valid_package(root)
    _write(
        root,
        "docs/ai-systems/example-system/example-system-ai-system-specification-v1.0.0.md",
        "---\n"
        "title: Example System AI System Specification\n"
        "id:\n"
        "object_type: ai-system-specification\n"
        "status: review\n"
        "version: \"1.0.0\"\n"
        "domain: example-system\n"
        "canonical_path: docs/ai-systems/example-system/example-system-ai-system-specification-v1.0.0.md\n"
        "---\n",
    )
    assert _codes(root) == ["VAL-AIS-003", "VAL-AIS-003"]


def test_package_metadata_mismatch_emits_val_ais_004(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _valid_package(root)
    _write(
        root,
        "docs/ai-systems/example-system/example-system-ai-system-specification-v1.0.0.md",
        _spec("wrong-domain", name="Example System"),
    )
    assert _codes(root) == ["VAL-AIS-004", "VAL-AIS-004"]


def test_malformed_yaml_suppresses_ais_metadata_cascade(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _valid_package(root)
    _write(
        root,
        "docs/ai-systems/example-system/example-system-ai-system-specification-v1.0.0.md",
        "---\ntitle: Bad\nowner: [\n---\n",
    )
    codes = _codes(root)
    assert "VAL-YAML-003" in codes
    assert "VAL-AIS-003" not in codes
    assert "VAL-AIS-004" not in codes
