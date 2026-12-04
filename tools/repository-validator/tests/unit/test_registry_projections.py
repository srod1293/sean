from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil

import pytest
import yaml

from repository_validator.models import ProjectionReference, RulesProjection
from repository_validator.parsing import DuplicateKeyError, ParsingError, safe_load_mapping
from repository_validator.registries import (
    ARCHITECTURE_PATHS,
    EXPECTED_ARTIFACT_FAMILIES,
    EXPECTED_COMPATIBILITY,
    EXPECTED_CONTROLLED_VALUES,
    EXPECTED_RULES,
    EXPECTED_RULE_ENVELOPE,
    REGISTRY_PATHS,
    RELEASED_RULE_IDS,
    _authority_diagnostics,
    _headings,
    load_projection_set,
    validate_projection_set,
)
from repository_validator.schema_validation import (
    UnsupportedSchemaError,
    validate_schema,
)


REPO_ROOT = Path(__file__).resolve().parents[4]
PROJECT_ROOT = REPO_ROOT / "tools" / "repository-validator"
FIXTURES = PROJECT_ROOT / "tests" / "fixtures" / "registry-projections"
SCHEMAS = (
    "registry-projection.schema.json", "rules.schema.json",
    "controlled-values.schema.json", "artifact-families.schema.json",
    "compatibility.schema.json",
)
AUTHORITIES = (*ARCHITECTURE_PATHS,
    "docs/ai-systems/ai-system-specification-standard.md",
    "docs/ai-systems/README.md",
    "tools/repository-validator/phase-4-workstream-3-validator-modernization-decision-log.md",
    "tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md",
)


def _copy_context(tmp_path: Path) -> Path:
    for relative in (*REGISTRY_PATHS.values(), *(f"tools/repository-validator/schemas/{name}" for name in SCHEMAS), *AUTHORITIES):
        source = REPO_ROOT / relative
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    return tmp_path


def _mapping(root: Path, name: str) -> dict[str, object]:
    return safe_load_mapping((root / REGISTRY_PATHS[name]).read_text(encoding="utf-8"))  # type: ignore[return-value]


def _write(root: Path, name: str, mapping: dict[str, object]) -> None:
    (root / REGISTRY_PATHS[name]).write_text(
        yaml.safe_dump(mapping, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )


def test_valid_complete_projection_set() -> None:
    result = validate_projection_set(REPO_ROOT)
    assert result.valid and not result.diagnostics
    projection_set = load_projection_set(REPO_ROOT)
    assert isinstance(projection_set.rules, RulesProjection)


def test_exact_released_catalog_and_clarified_contracts() -> None:
    projection = load_projection_set(REPO_ROOT).rules
    rules = {rule.rule_id: rule for rule in projection.rules}
    assert set(rules) == RELEASED_RULE_IDS and len(rules) == 32
    assert rules["VAL-CTX-001"].title == "Repository context is unavailable."
    assert rules["VAL-CTX-001"].severity == "BLOCKING"
    assert rules["VAL-CTX-001"].classification == "repository-context diagnostic"
    assert rules["VAL-CTX-001"].layer == "Repository/context"
    assert rules["VAL-CTX-001"].package_2a_treatment == "catalog-only"
    assert rules["VAL-CTX-001"].release_status == "released"
    assert rules["VAL-FAM-001"].title == "Artifact family cannot be resolved."
    assert rules["VAL-FAM-001"].severity == "BLOCKING"
    assert rules["VAL-FAM-002"].title == "Artifact matches multiple families."
    assert rules["VAL-FAM-002"].severity == "ERROR"
    assert rules["VAL-FAM-101"].title == "Architecture-family field is missing."
    assert rules["VAL-FAM-101"].severity == "ERROR"
    assert rules["VAL-PATH-001"].title == "Canonical path is invalid"
    assert rules["VAL-PATH-001"].classification == "artifact-validation-rule"
    assert rules["VAL-PATH-001"].layer == "Repository"
    assert rules["VAL-PATH-001"].severity == "ERROR"
    assert rules["VAL-PATH-002"].title == "Canonical path does not match repository location"
    assert rules["VAL-PATH-002"].classification == "artifact-validation-rule"
    assert rules["VAL-PATH-002"].layer == "Repository"
    assert rules["VAL-PATH-002"].severity == "ERROR"
    assert all(rule_id not in rules for rule_id in ("VAL-CTX-002", "VAL-FAM-201", "VAL-FAM-202", "VAL-FAM-203", "VAL-FAM-204"))
    assert rules["VAL-YAML-005"].title == "YAML front matter root is not a mapping."
    assert rules["VAL-YAML-005"].severity == "ERROR"
    assert tuple(ref.section for ref in rules["VAL-YAML-005"].authority) == (
        "6. YAML Front Matter", "7. Universal Core Metadata",
    )
    assert rules["VAL-META-005"].title == "A universal core field has an invalid YAML type."
    assert len(rules["VAL-META-005"].authority) == 6
    assert rules["VAL-CTX-004"].severity == "BLOCKING"
    assert rules["VAL-CTX-004"].package_2a_treatment == "projection-validation"
    assert rules["VAL-CFG-001"].severity == "not-applicable"
    assert rules["VAL-CFG-001"].package_2a_treatment == "projection-validation"
    assert sum(rule.rule_id == "VAL-COMPAT-002" for rule in projection.rules) == 1


def test_all_explicit_semantic_contracts_equal_governed_projections() -> None:
    rules = _mapping(REPO_ROOT, "rules")
    assert {key: value for key, value in rules.items() if key != "rules"} == EXPECTED_RULE_ENVELOPE
    assert tuple(rules["rules"]) == EXPECTED_RULES
    assert _mapping(REPO_ROOT, "controlled-values") == EXPECTED_CONTROLLED_VALUES
    assert _mapping(REPO_ROOT, "artifact-families") == EXPECTED_ARTIFACT_FAMILIES
    assert _mapping(REPO_ROOT, "compatibility") == EXPECTED_COMPATIBILITY


def test_controlled_values_are_exact_and_canonical_only() -> None:
    projection = load_projection_set(REPO_ROOT).controlled_values
    assert len(projection.object_types) == 12
    assert tuple(value.value for value in projection.lifecycles) == (
        "approved", "archived", "draft", "published", "review",
    )
    assert projection.core_field_order == ("title", "id", "object_type", "status")
    assert not {"architecture-standard", "needs-review"} & {value.value for value in projection.object_types + projection.lifecycles}


def test_architecture_scope_and_deferred_exclusion_are_exact() -> None:
    family = load_projection_set(REPO_ROOT).artifact_family
    assert tuple(item.path for item in family.artifacts) == ARCHITECTURE_PATHS
    assert family.excluded_paths == ("docs/architecture/repository-metadata-standard.md",)
    assert family.artifacts[0].classification == "supporting-context"
    assert family.artifacts[8].classification == "compatibility-evidence"
    assert all("ai-system" not in item.path.lower() for item in family.artifacts)


def test_compatibility_entries_are_exact_and_do_not_reference_strict_catalog_rule() -> None:
    entries = load_projection_set(REPO_ROOT).compatibility.entries
    assert len(entries) == 3
    assert tuple(entry.rule_id for entry in entries) == (
        "VAL-COMPAT-001", "VAL-REG-002", "VAL-VER-002",
    )
    assert all(entry.scope_paths == ("docs/architecture/09-readme-navigation-standard.md",) for entry in entries)
    assert all(entry.rule_id != "VAL-COMPAT-002" for entry in entries)
    assert all(entry.severity == "WARNING" for entry in entries)
    assert all(entry.repository_compatible == "permitted" for entry in entries)
    assert all(entry.repository_validated == "not permitted" for entry in entries)
    text = (REPO_ROOT / REGISTRY_PATHS["compatibility"]).read_text(encoding="utf-8")
    assert "lifecycle" not in text.lower() and "blank-id" not in text.lower() and "AIS-" not in text


def test_schema_validator_positive_unknown_missing_and_adversarial() -> None:
    schema = {"type": "object", "additionalProperties": False, "required": ["name"], "properties": {"name": {"type": "string", "minLength": 1, "pattern": "[a-z]+"}}}
    original = {"name": "valid"}
    snapshot = deepcopy(original)
    assert validate_schema(original, schema) == () and original == snapshot
    assert {issue.keyword for issue in validate_schema({"extra": True}, schema)} == {"required", "additionalProperties"}
    unsupported = json.loads((FIXTURES / "unsupported-schema.json").read_text(encoding="utf-8"))
    with pytest.raises(UnsupportedSchemaError):
        validate_schema({}, unsupported)


@pytest.mark.parametrize("keyword,operand", [
    ("required", "name"),
    ("additionalProperties", "false"),
    ("minItems", "one"),
    ("minItems", True),
    ("minLength", "1"),
    ("pattern", "["),
    ("properties", []),
    ("items", []),
    ("required", ["name", "name"]),
    ("required", [123]),
])
def test_malformed_supported_schema_operands_are_bounded(keyword: str, operand: object) -> None:
    with pytest.raises(UnsupportedSchemaError, match=f"Invalid schema operand for {keyword}"):
        validate_schema({}, {"type": "object", keyword: operand})


@pytest.mark.parametrize("keyword,operand", [
    ("required", "name"), ("additionalProperties", "false"),
    ("minItems", "one"), ("pattern", "["), ("required", [123]),
])
def test_malformed_schema_maps_to_safe_configuration_diagnostic(
    tmp_path: Path, keyword: str, operand: object
) -> None:
    root = _copy_context(tmp_path)
    schema_path = root / "tools/repository-validator/schemas/rules.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    schema[keyword] = operand
    schema_path.write_text(json.dumps(schema), encoding="utf-8")
    result = validate_projection_set(root)
    assert not result.valid
    assert [(item.code, item.message) for item in result.diagnostics] == [
        ("VAL-CFG-001", "Projection or schema configuration is malformed.")
    ]


def test_duplicate_key_and_non_mapping_fixtures() -> None:
    with pytest.raises(DuplicateKeyError):
        safe_load_mapping((FIXTURES / "duplicate-key.yaml").read_text(encoding="utf-8"))
    with pytest.raises(ParsingError, match="mapping"):
        safe_load_mapping((FIXTURES / "non-mapping-root.yaml").read_text(encoding="utf-8"))


@pytest.mark.parametrize("mutation", ["unknown", "missing", "version"])
def test_strict_schema_and_projection_version_failures(tmp_path: Path, mutation: str) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "rules")
    if mutation == "unknown":
        mapping["unexpected"] = True
    elif mutation == "missing":
        mapping.pop("owner")
    else:
        mapping["projection_version"] = "2.0.0"
    _write(root, "rules", mapping)
    result = validate_projection_set(root)
    assert not result.valid and {item.code for item in result.diagnostics} == {"VAL-CFG-001"}


@pytest.mark.parametrize("mutation", ["duplicate", "reserved", "unordered"])
def test_rule_catalog_semantic_failures(tmp_path: Path, mutation: str) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "rules")
    rules = mapping["rules"]
    assert isinstance(rules, list)
    if mutation == "duplicate":
        rules[-1]["rule_id"] = rules[0]["rule_id"]
    elif mutation == "reserved":
        rules[-1]["rule_id"] = "VAL-META-004"
    else:
        rules[0], rules[1] = rules[1], rules[0]
    _write(root, "rules", mapping)
    result = validate_projection_set(root)
    assert not result.valid and any(item.code == "VAL-CFG-001" for item in result.diagnostics)


@pytest.mark.parametrize(("field", "value"), [
    ("title", "Changed meaning."),
    ("severity", "INFO"),
    ("classification", "changed-classification"),
    ("layer", "changed-layer"),
    ("remediation", "Changed remediation."),
    ("package_2a_treatment", "changed-treatment"),
    ("release_status", "changed-status"),
])
def test_complete_released_rule_contract_is_frozen(tmp_path: Path, field: str, value: str) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "rules")
    mapping["rules"][0][field] = value
    _write(root, "rules", mapping)
    result = validate_projection_set(root)
    assert not result.valid and {item.code for item in result.diagnostics} == {"VAL-CFG-001"}


@pytest.mark.parametrize(("field", "value"), [
    ("path", "docs/architecture/04-relationship-model.md"),
    ("governing_id", "WRONG"),
    ("expected_version", "9.9.9"),
    ("section", "Changed Section"),
])
def test_rule_authority_contract_is_frozen(tmp_path: Path, field: str, value: str) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "rules")
    mapping["rules"][1]["authority"][0][field] = value
    _write(root, "rules", mapping)
    assert not validate_projection_set(root).valid


@pytest.mark.parametrize(("field", "value"), [
    ("authority_id", None), ("expected_version", None),
])
def test_direct_family_authority_tuple_cannot_be_weakened(
    tmp_path: Path, field: str, value: object
) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "artifact-families")
    mapping["families"][0]["artifacts"][1][field] = value
    _write(root, "artifact-families", mapping)
    assert not validate_projection_set(root).valid


def test_noncanonical_authority_path_is_rejected(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "rules")
    mapping["rules"][1]["authority"][0]["path"] = "docs/architecture/./03-metadata-standard.md"
    _write(root, "rules", mapping)
    assert not validate_projection_set(root).valid


def test_workstream_reference_cannot_be_policy_authority(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "rules")
    mapping["authorities"][1]["reference_type"] = "policy-authority"
    _write(root, "rules", mapping)
    assert not validate_projection_set(root).valid


def test_unknown_compatibility_rule_reference_is_rejected(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "compatibility")
    mapping["compatibility_entries"][0]["rule_id"] = "VAL-COMPAT-002"
    _write(root, "compatibility", mapping)
    result = validate_projection_set(root)
    assert not result.valid and all(item.code == "VAL-CFG-001" for item in result.diagnostics)


def test_compatibility_permission_metadata_omission_is_rejected(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "compatibility")
    mapping["compatibility_entries"][0].pop("repository-validated")
    _write(root, "compatibility", mapping)
    result = validate_projection_set(root)
    assert not result.valid and {item.code for item in result.diagnostics} == {"VAL-CFG-001"}


@pytest.mark.parametrize("registry", ["controlled-values", "artifact-families", "compatibility"])
def test_exact_governance_payload_boundaries_are_enforced(tmp_path: Path, registry: str) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, registry)
    if registry == "controlled-values":
        mapping["object_types"][0]["value"] = "unapproved-type"
    elif registry == "artifact-families":
        mapping["families"][0]["artifacts"][0]["classification"] = "policy-authority"
    else:
        mapping["compatibility_entries"][0]["legacy_form"] = ["title", "id"]
    _write(root, registry, mapping)
    result = validate_projection_set(root)
    assert not result.valid and "VAL-CFG-001" in {item.code for item in result.diagnostics}


@pytest.mark.parametrize("mutation", ["controlled-meaning", "family-authority", "compatibility-permission", "compatibility-treatment"])
def test_explicit_semantic_contract_rejects_non_rule_mutations(
    tmp_path: Path, mutation: str
) -> None:
    root = _copy_context(tmp_path)
    if mutation == "controlled-meaning":
        mapping = _mapping(root, "controlled-values")
        mapping["object_types"][0]["meaning"] = "Changed meaning"
        registry = "controlled-values"
    elif mutation == "family-authority":
        mapping = _mapping(root, "artifact-families")
        mapping["families"][0]["artifacts"][1]["authority_id"] = "WRONG"
        registry = "artifact-families"
    else:
        mapping = _mapping(root, "compatibility")
        field = "repository-compatible" if mutation == "compatibility-permission" else "canonical_treatment"
        mapping["compatibility_entries"][0][field] = "changed"
        registry = "compatibility"
    _write(root, registry, mapping)
    assert not validate_projection_set(root).valid


def test_malformed_registry_yaml_is_configuration_failure(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    (root / REGISTRY_PATHS["rules"]).write_text("rules: [", encoding="utf-8")
    result = validate_projection_set(root)
    assert not result.valid and result.diagnostics[0].code == "VAL-CFG-001"


def test_missing_authority_is_distinct_blocking_context(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    (root / "docs/architecture/03-metadata-standard.md").unlink()
    result = validate_projection_set(root)
    assert not result.valid and "VAL-CTX-004" in {item.code for item in result.diagnostics}
    assert "VAL-CFG-001" not in {item.code for item in result.diagnostics}


def test_missing_and_ambiguous_authority_sections(tmp_path: Path) -> None:
    root = _copy_context(tmp_path)
    mapping = _mapping(root, "controlled-values")
    mapping["authorities"][0]["section"] = "Nonexistent Exact Heading"
    _write(root, "controlled-values", mapping)
    missing = validate_projection_set(root)
    assert any(item.message == "Cited authority section is missing." for item in missing.diagnostics)
    root = _copy_context(tmp_path / "ambiguous")
    authority = root / "docs/architecture/03-metadata-standard.md"
    authority.write_text(authority.read_text(encoding="utf-8-sig") + "\n## 13. Canonical Object-Type Registry\n", encoding="utf-8")
    ambiguous = validate_projection_set(root)
    assert any(item.message == "Cited authority section is ambiguous." for item in ambiguous.diagnostics)


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
def test_atx_heading_parsing_preserves_literal_hash_and_closing_markers(newline: str) -> None:
    markdown = newline.join((
        "\ufeff---", "title: Example", "---", "## C#", "## Heading ##",
        "## `code #`", "```", "## Fenced", "```", "## Duplicate", "## Duplicate",
    ))
    assert _headings(markdown) == ("C#", "Heading", "`code #`", "Duplicate", "Duplicate")


def test_numbered_heading_matches_exactly_and_case_sensitively() -> None:
    exact = ProjectionReference(
        "tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md", "implementation-governance",
        "13. Rule Identifier Contract", None, "1.0.0", None,
    )
    assert _authority_diagnostics(REPO_ROOT, exact) == []
    wrong_case = ProjectionReference(
        "tools/repository-validator/phase-4-workstream-3-validator-modernization-implementation-specification.md", "implementation-governance",
        "13. rule identifier contract", None, "1.0.0", None,
    )
    diagnostics = _authority_diagnostics(REPO_ROOT, wrong_case)
    assert [item.message for item in diagnostics] == ["Cited authority section is missing."]


@pytest.mark.parametrize(("old", "new", "code"), [
    ('id: ARC-MET-001', 'id: WRONG', "VAL-CFG-001"),
    ('version: "2.1.0"', 'version: "9.9.9"', "VAL-CTX-003"),
    ('owner: Repository Architecture', 'owner: Wrong Owner', "VAL-CFG-001"),
    ('status: draft', 'status: approved', "VAL-CFG-001"),
])
def test_authority_front_matter_drift(tmp_path: Path, old: str, new: str, code: str) -> None:
    root = _copy_context(tmp_path)
    authority = root / "docs/architecture/03-metadata-standard.md"
    authority.write_text(authority.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
    result = validate_projection_set(root)
    assert code in {item.code for item in result.diagnostics}


def test_validation_does_not_mutate_repository_inputs() -> None:
    paths = [REPO_ROOT / path for path in REGISTRY_PATHS.values()]
    before = {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    assert validate_projection_set(REPO_ROOT).valid
    after = {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    assert before == after


def test_no_deferred_registry_or_later_scope_module_exists() -> None:
    for name in ("namespaces.yaml", "domain-tokens.yaml", "relationships.yaml", "id-allocations.yaml"):
        assert not (PROJECT_ROOT / "registries" / name).exists()
    package = PROJECT_ROOT / "src" / "repository_validator"
    for relative in (
        "compatibility.py",
        "repository.py",
        "rules/__init__.py",
        "rules/family.py",
        "rules/identity.py",
        "rules/paths.py",
        "rules/structural.py",
        "rules/registry.py",
    ):
        assert (package / relative).exists()
    for relative in (
        "publication.py",
        "families",
        "rules/core.py",
        "rules/relationships.py",
        "rules/links.py",
        "rules/publication.py",
    ):
        assert not (package / relative).exists()
