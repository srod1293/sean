from __future__ import annotations

from pathlib import Path
import shutil

import pytest
import yaml

from repository_validator.engine import validate_current_tree_ai_system_packages
from repository_validator.models import AggregateState, ValidationLayer
from repository_validator.parsing import parse_artifact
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
    id_line = 'id: ""' if live_id is None else f"id: {live_id}"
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


def test_meeting_recap_version_authority_and_lifecycle() -> None:
    index = REPO_ROOT / "docs/ai-systems/meeting-recap/README.md"
    versions = parse_artifact(index.name, index, index.read_bytes()).metadata["version_authority"]
    assert {version: entry["authority"] for version, entry in versions.items()} == {
        "1.0.0": "canonical", "1.1.0": "candidate"
    }
    for version, entry in versions.items():
        spec = index.parent / entry["specification"]
        metadata = parse_artifact(spec.name, spec, spec.read_bytes()).metadata
        assert (metadata["version"], metadata["status"], metadata["id"]) == (version, "review", "")
    assert versions["1.0.0"]["source"]["revision"] == "f4a59e4c433bebc4e0a295341454de3aeecf76e9"


def _versioned_package(root: Path) -> dict:
    domain = "example-system"
    versions = {}
    for version, authority in (("1.0.0", "canonical"), ("1.1.0", "candidate")):
        spec = f"{domain}-ai-system-specification-v{version}.md"
        _write(root, f"docs/ai-systems/{domain}/{spec}", _spec(domain, version=version))
        entry = {"authority": authority, "specification": spec}
        for role, directory, object_type in (
            ("knowledge", "knowledge", "reference"),
            ("behavior", "behavior", "prompt"),
        ):
            path = f"docs/ai-platforms/{directory}/{domain}-v{version}.md"
            _write(root, path, (
                f'---\ntitle: Example {role}\nid: ""\nobject_type: {object_type}\n'
                f'status: review\nversion: "{version}"\ndomain: {domain}\ncanonical_path: {path}\n---\n'
            ))
            entry[role] = path
        prompt = f"docs/ai-platforms/prompts/{domain}-v{version}.md"
        _write(root, prompt, "# Example prompt\n")
        entry["source"] = {"path": prompt}
        versions[version] = entry
    return versions


def _write_version_authority(root: Path, versions: dict) -> None:
    _write(
        root, "docs/ai-systems/example-system/README.md",
        "---\n" + yaml.safe_dump({"version_authority": versions}) + "---\n# Example System\n",
    )


def test_canonical_baseline_and_review_candidate_are_independently_validated(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    versions = _versioned_package(root)
    _write_version_authority(root, versions)
    assert _codes(root) == []

    candidate = root / "docs/ai-systems/example-system" / versions["1.1.0"]["specification"]
    source = candidate.read_text(encoding="utf-8").replace("status: review", "status: published")
    candidate.write_text(source, encoding="utf-8")
    assert sorted(_codes(root)) == ["VAL-AIS-004", "VAL-META-003"]


@pytest.mark.parametrize(
    ("change", "code"),
    [
        ("competing-baselines", "VAL-AIS-002"),
        ("missing-authority", "VAL-AIS-002"),
        ("duplicate-version", "VAL-AIS-002"),
        ("unlisted-version", "VAL-AIS-002"),
        ("missing-companion", "VAL-AIS-004"),
        ("wrong-companion-version", "VAL-AIS-004"),
        ("wrong-source-version", "VAL-AIS-004"),
    ],
)
def test_invalid_version_authority_or_reference(tmp_path: Path, change: str, code: str) -> None:
    root = _copy_context(tmp_path)
    versions = _versioned_package(root)
    if change == "competing-baselines":
        versions["1.1.0"]["authority"] = "canonical"
    elif change == "missing-authority":
        del versions["1.1.0"]["authority"]
    elif change == "missing-companion":
        (root / versions["1.1.0"]["knowledge"]).unlink()
    elif change == "wrong-companion-version":
        versions["1.1.0"]["behavior"] = versions["1.0.0"]["behavior"]
    elif change == "wrong-source-version":
        versions["1.1.0"]["source"] = versions["1.0.0"]["source"]
    elif change == "unlisted-version":
        del versions["1.1.0"]
    _write_version_authority(root, versions)
    if change == "duplicate-version":
        index = root / "docs/ai-systems/example-system/README.md"
        text = index.read_text(encoding="utf-8").replace(
            "version_authority:\n", 'version_authority:\n  "1.0.0": {}\n'
        )
        index.write_text(text, encoding="utf-8")
    assert code in _codes(root)


def test_duplicate_ais_id_across_distinct_systems_is_rejected(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    for domain in ("example-system", "other-system"):
        path = root / _valid_package(root, domain)
        path.write_text(path.read_text(encoding="utf-8").replace('id: ""', "id: AIS-EXAMPLE-001"), encoding="utf-8")
    assert _codes(root) == ["VAL-AIS-004", "VAL-AIS-004"]


def test_invalid_assigned_ais_id_form_is_rejected(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    path = root / _valid_package(root)
    path.write_text(path.read_text(encoding="utf-8").replace('id: ""', "id: invalid-id"), encoding="utf-8")
    assert _codes(root) == ["VAL-AIS-004"]


def test_valid_package_with_unresolved_id_is_allowed(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    _valid_package(root)
    assert _codes(root) == []


@pytest.mark.parametrize(
    ("replacement", "status", "expected"),
    [
        ("id:", "review", "VAL-META-005"),
        ('id: " "', "review", "VAL-META-003"),
        ('id: ""', "published", "VAL-META-003"),
        ('id: ""', "approved", "VAL-META-003"),
    ],
)
def test_unresolved_id_exception_does_not_mask_invalid_id(
    tmp_path: Path, replacement: str, status: str, expected: str
) -> None:
    root = _copy_context(tmp_path)
    path = root / _valid_package(root)
    source = path.read_text(encoding="utf-8").replace('id: ""', replacement)
    source = source.replace("status: review", f"status: {status}")
    path.write_text(source, encoding="utf-8")
    assert _codes(root) == [expected]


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
    assert _codes(root) == ["VAL-AIS-002"]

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
        'id: ""\n'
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
