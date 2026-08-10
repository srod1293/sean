import json
from pathlib import Path

import pytest

from repository_validator.parsing import (
    DuplicateKeyError,
    ParsingError,
    decode_source,
    safe_load_mapping,
    separate_front_matter,
)


SCHEMA_PATH = Path(__file__).resolve().parents[2] / "schemas" / "registry-projection.schema.json"


def _matches_type(value: object, expected: str) -> bool:
    return {
        "array": lambda: isinstance(value, list),
        "integer": lambda: type(value) is int,
        "null": lambda: value is None,
        "object": lambda: isinstance(value, dict),
        "string": lambda: isinstance(value, str),
    }[expected]()


def _assert_schema(
    value: object, schema: dict[str, object], path: str = "$"
) -> None:
    expected_types = schema.get("type")
    if expected_types is not None:
        expected_types = [expected_types] if isinstance(expected_types, str) else expected_types
        assert any(_matches_type(value, expected) for expected in expected_types), (
            f"{path}: expected type {' or '.join(expected_types)}, got {type(value).__name__}"
        )
    if isinstance(value, dict):
        required = set(schema.get("required", []))
        properties = schema.get("properties", {})
        assert required <= set(value), f"{path}: missing required fields {required - set(value)}"
        if schema.get("additionalProperties") is False:
            assert set(value) <= set(properties), (
                f"{path}: unexpected fields {set(value) - set(properties)}"
            )
        for name, item in value.items():
            if name in properties:
                _assert_schema(item, properties[name], f"{path}.{name}")
    if isinstance(value, list):
        assert len(value) >= schema.get("minItems", 0), f"{path}: too few items"
        for index, item in enumerate(value):
            _assert_schema(item, schema["items"], f"{path}[{index}]")
    if isinstance(value, str):
        assert len(value) >= schema.get("minLength", 0), f"{path}: string is too short"


def _assert_registry_contract(payload: dict[str, object]) -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    _assert_schema(payload, schema)
from repository_validator.registries import (
    RegistryLoadError,
    extract_projection_metadata,
    read_registry_mapping,
)


def valid_projection() -> dict[str, object]:
    return {
        "registry_name": "example",
        "schema_version": "1.0.0",
        "projection_version": "1.0.0",
        "owner": "Repository Architecture",
        "authorities": [
            {
                "path": "docs/architecture/03-metadata-standard.md",
                "governing_id": "ARC-MET-001",
                "expected_version": "2.0.0",
                "reference_type": "policy-authority",
            }
        ],
    }


def test_valid_registry_projection_metadata() -> None:
    metadata = extract_projection_metadata(valid_projection())
    assert metadata.projection_version == "1.0.0"
    assert len(metadata.authorities) == 1
    assert metadata.authorities[0].governing_id == "ARC-MET-001"
    assert set(metadata.to_dict()) == {
        "registry_name", "schema_version", "projection_version", "owner", "authorities"
    }
    _assert_registry_contract(metadata.to_dict())


def test_registry_schema_contract_rejects_invalid_payloads() -> None:
    valid = extract_projection_metadata(valid_projection()).to_dict()
    _assert_registry_contract(valid)

    empty_authorities = dict(valid, authorities=[])
    with pytest.raises(AssertionError):
        _assert_registry_contract(empty_authorities)

    malformed_authority = dict(valid, authorities=[{"owner": "Architecture"}])
    with pytest.raises(AssertionError, match=r"authorities\[0\].*missing required.*path"):
        _assert_registry_contract(malformed_authority)


@pytest.mark.parametrize(
    ("mutate", "message"),
    [
        (lambda p: p.pop("schema_version"), "schema_version"),
        (lambda p: p.__setitem__("authorities", "bad"), "authorities"),
        (lambda p: p.__setitem__("authorities", []), "authorities"),
        (lambda p: p.__setitem__("authorities", [{}]), "authorities"),
        (
            lambda p: p.__setitem__("authorities", [{"path": "a", "reference_type": "policy-authority", "extra": True}]),
            "unexpected fields",
        ),
        (lambda p: p.__setitem__("owner", 1), "owner"),
        (lambda p: p.__setitem__("projection_version", ""), "projection_version"),
        (
            lambda p: p.__setitem__("authorities", [{"path": "a", "reference_type": "policy-authority", "owner": []}]),
            "owner",
        ),
    ],
)
def test_complete_registry_contract_rejects_schema_violations(
    mutate: object, message: str
) -> None:
    payload = extract_projection_metadata(valid_projection()).to_dict()
    mutate(payload)
    with pytest.raises(AssertionError, match=message):
        _assert_registry_contract(payload)


def test_registry_contract_preserves_schema_allowed_top_level_extensions() -> None:
    payload = extract_projection_metadata(valid_projection()).to_dict()
    payload["governed_entries"] = []
    _assert_registry_contract(payload)


@pytest.mark.parametrize(
    "change",
    [
        {"projection_version": ""},
        {"authorities": []},
        {"authorities": [{}]},
        {"authorities": [{"path": "authority.md", "expected_version": "   "}]},
    ],
)
def test_invalid_registry_projection_metadata(change: dict[str, object]) -> None:
    projection = valid_projection()
    projection.update(change)
    with pytest.raises(RegistryLoadError):
        extract_projection_metadata(projection)


def test_yaml_root_and_empty_yaml() -> None:
    assert safe_load_mapping("") == {}
    with pytest.raises(ParsingError, match="mapping"):
        safe_load_mapping("- item\n")


def test_duplicate_yaml_key() -> None:
    with pytest.raises(DuplicateKeyError):
        safe_load_mapping("owner: one\nowner: two\n")


def test_invalid_utf8() -> None:
    with pytest.raises(ParsingError, match="UTF-8"):
        decode_source(b"\xff")


def test_registry_file_invalid_utf8_is_controlled(tmp_path: Path) -> None:
    path = tmp_path / "registry.yaml"
    path.write_bytes(b"\xff")
    with pytest.raises(RegistryLoadError, match="unreadable"):
        read_registry_mapping(path)


def test_missing_and_unclosed_front_matter() -> None:
    missing = "# Heading\nbody\n"
    assert separate_front_matter(missing).front_matter_text is None
    unclosed = "---\ntitle: Example\nbody\n"
    document = separate_front_matter(unclosed)
    assert document.front_matter_text is None
    assert document.markdown_body == unclosed


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
def test_front_matter_newline_styles(newline: str) -> None:
    text = newline.join(("---", "title: Example", "---", "# Body", ""))
    document = separate_front_matter(text)
    assert document.front_matter_text == f"title: Example{newline}"
    assert document.markdown_body == f"# Body{newline}"
