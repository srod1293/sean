from copy import deepcopy
import json
from pathlib import Path

import pytest

from repository_validator.models import (
    AggregateState,
    AuthorityReference,
    Finding,
    Severity,
    ValidationContext,
    ValidationLayer,
    ValidationRequest,
    ValidationResult,
    ProjectionEnvelope,
    ProjectionReference,
)


SCHEMA_PATH = Path(__file__).resolve().parents[2] / "schemas" / "validation-result.schema.json"


def _resolve_ref(root: dict[str, object], reference: str) -> dict[str, object]:
    assert reference.startswith("#/"), f"unsupported nonlocal schema reference: {reference}"
    resolved: object = root
    for part in reference[2:].split("/"):
        assert isinstance(resolved, dict) and part in resolved, (
            f"unresolved schema reference: {reference}"
        )
        resolved = resolved[part]
    assert isinstance(resolved, dict), f"schema reference is not an object: {reference}"
    return resolved


def _matches_type(value: object, expected: str) -> bool:
    return {
        "array": lambda: isinstance(value, list),
        "boolean": lambda: type(value) is bool,
        "integer": lambda: type(value) is int,
        "null": lambda: value is None,
        "object": lambda: isinstance(value, dict),
        "string": lambda: isinstance(value, str),
    }[expected]()


def _assert_schema(
    value: object,
    schema: dict[str, object],
    root: dict[str, object],
    path: str = "$",
) -> None:
    if "$ref" in schema:
        _assert_schema(value, _resolve_ref(root, schema["$ref"]), root, path)
        return
    alternatives = schema.get("oneOf", schema.get("anyOf"))
    if alternatives is not None:
        matches = 0
        for alternative in alternatives:
            try:
                _assert_schema(value, alternative, root, path)
            except AssertionError:
                continue
            matches += 1
        required_matches = 1 if "oneOf" in schema else None
        assert matches and (required_matches is None or matches == required_matches), (
            f"{path}: value does not match the permitted alternative shape"
        )
        return
    if "const" in schema:
        assert value == schema["const"], f"{path}: expected constant {schema['const']!r}"
    if "enum" in schema:
        assert value in schema["enum"], f"{path}: invalid enum value {value!r}"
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
                _assert_schema(item, properties[name], root, f"{path}.{name}")
    if isinstance(value, list):
        assert len(value) >= schema.get("minItems", 0), f"{path}: too few items"
        if "items" in schema:
            for index, item in enumerate(value):
                _assert_schema(item, schema["items"], root, f"{path}[{index}]")
    if isinstance(value, str):
        assert len(value) >= schema.get("minLength", 0), f"{path}: string is too short"
    if type(value) is int and "minimum" in schema:
        assert value >= schema["minimum"], f"{path}: value is below minimum"


def _assert_validation_result_contract(payload: dict[str, object]) -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    _assert_schema(payload, schema, schema)


def test_enum_serialization_is_stable() -> None:
    assert [severity.value for severity in Severity] == [
        "INFO",
        "WARNING",
        "ERROR",
        "BLOCKING",
    ]
    assert [state.value for state in AggregateState] == [
        "valid",
        "valid-with-warnings",
        "invalid",
        "blocked",
    ]


def test_result_serialization_and_finding_order() -> None:
    request = ValidationRequest(targets=("z.md",))
    authority = AuthorityReference(path="docs/authority.md", governing_id="EXAMPLE")
    findings = (
        Finding(
            "B", Severity.WARNING, ValidationLayer.STRUCTURAL, "later", path="z.md"
        ),
        Finding(
            "A",
            Severity.ERROR,
            ValidationLayer.STRUCTURAL,
            "first",
            path="a.md",
            authority=authority,
        ),
    )
    result = ValidationResult(
        schema_version="0.2.0",
        validator_version="0.2.0",
        request=request,
        aggregate_state=AggregateState.INVALID,
        exit_code=1,
        context=ValidationContext(runtime_metadata={"volatile": True}),
        findings=findings,
    )
    payload = result.to_dict()
    assert [finding["code"] for finding in payload["findings"]] == ["A", "B"]
    assert "runtime_metadata" not in payload["context"]
    assert payload["counts"]["ERROR"] == 1
    assert payload["counts"]["WARNING"] == 1
    assert payload["readiness"]["repository_validated_status"] == "not-evaluated"
    _assert_validation_result_contract(payload)


def test_complete_result_schema_contract_rejects_structural_errors() -> None:
    payload = ValidationResult(
        "0.2.0", "0.2.0", ValidationRequest(("a.md",)), AggregateState.VALID, 0,
        ValidationContext(),
    ).to_dict()
    _assert_validation_result_contract(payload)

    missing = deepcopy(payload)
    del missing["request"]
    with pytest.raises(AssertionError, match="missing required"):
        _assert_validation_result_contract(missing)

    unexpected = deepcopy(payload)
    unexpected["unexpected"] = True
    with pytest.raises(AssertionError, match="unexpected fields"):
        _assert_validation_result_contract(unexpected)

    invalid_enum = deepcopy(payload)
    invalid_enum["aggregate_state"] = "unknown"
    with pytest.raises(AssertionError):
        _assert_validation_result_contract(invalid_enum)


def _result_with_finding() -> dict[str, object]:
    authority = AuthorityReference(path="docs/authority.md", governing_id="ARC-001")
    finding = Finding(
        "VAL-TEST-001", Severity.ERROR, ValidationLayer.STRUCTURAL, "message",
        path="docs/a.md", line=1, column=2, field="title", authority=authority,
        remediation="fix it",
    )
    return ValidationResult(
        "0.2.0", "0.2.0", ValidationRequest(("a.md",)), AggregateState.INVALID, 1,
        ValidationContext(), findings=(finding,),
    ).to_dict()


@pytest.mark.parametrize(
    ("case", "mutate", "message"),
    [
        ("schema version", lambda p: p.__setitem__("schema_version", "9.9.9"), "schema_version"),
        ("missing top-level", lambda p: p.pop("request"), "missing required"),
        ("unexpected top-level", lambda p: p.__setitem__("extra", True), "unexpected fields"),
        ("aggregate enum", lambda p: p.__setitem__("aggregate_state", "unknown"), "aggregate_state"),
        ("readiness array", lambda p: p.__setitem__("readiness_claims", "bad"), "readiness_claims"),
        ("readiness object", lambda p: p.__setitem__("readiness", "bad"), "readiness"),
        ("findings array", lambda p: p.__setitem__("findings", {}), "findings"),
        ("line string", lambda p: p["findings"][0].__setitem__("line", "1"), "line"),
        ("line boolean", lambda p: p["findings"][0].__setitem__("line", True), "line"),
        ("column string", lambda p: p["findings"][0].__setitem__("column", "2"), "column"),
        ("incomplete counts", lambda p: p.__setitem__("counts", {}), "counts"),
        ("unexpected count", lambda p: p["counts"].__setitem__("OTHER", 0), "counts"),
        ("negative count", lambda p: p["counts"].__setitem__("ERROR", -1), "counts.ERROR"),
        ("string count", lambda p: p["counts"].__setitem__("ERROR", "1"), "counts.ERROR"),
        ("severity enum", lambda p: p["findings"][0].__setitem__("severity", "BAD"), "severity"),
        ("layer enum", lambda p: p["findings"][0].__setitem__("layer", "bad"), "layer"),
        ("authority shape", lambda p: p["findings"][0].__setitem__("authority", {}), "authority"),
        ("nullable shape", lambda p: p["findings"][0].__setitem__("field", []), "field"),
    ],
)
def test_complete_result_contract_rejects_each_schema_violation(
    case: str, mutate: object, message: str
) -> None:
    payload = _result_with_finding()
    mutate(payload)
    with pytest.raises(AssertionError, match=message):
        _assert_validation_result_contract(payload)


def test_context_runtime_mapping_is_controlled() -> None:
    source = {"runtime": "value"}
    context = ValidationContext(runtime_metadata=source)
    source["runtime"] = "changed"
    assert context.runtime_metadata["runtime"] == "value"


def test_projection_models_are_frozen_and_tuple_backed() -> None:
    reference = ProjectionReference("docs/authority.md", "policy-authority")
    envelope = ProjectionEnvelope("example", "1.0.0", "1.0.0", "Owner", (reference,))
    assert isinstance(envelope.authorities, tuple)
    with pytest.raises((AttributeError, TypeError)):
        envelope.owner = "Changed"


def test_request_output_format_contract() -> None:
    assert ValidationRequest(("a.md",), output_format="console").output_format == "console"
    assert ValidationRequest(("a.md",), output_format="json").output_format == "json"
    with pytest.raises(ValueError, match="output_format"):
        ValidationRequest(("a.md",), output_format="yaml")
    with pytest.raises(ValueError, match="exactly one target"):
        ValidationRequest(("a.md", "b.md"))


@pytest.mark.parametrize(
    ("state", "exit_code"),
    [
        (AggregateState.VALID, 0),
        (AggregateState.VALID_WITH_WARNINGS, 0),
        (AggregateState.INVALID, 1),
        (AggregateState.BLOCKED, 2),
    ],
)
def test_result_state_exit_contract(state: AggregateState, exit_code: int) -> None:
    result = ValidationResult(
        "0.2.0", "0.2.0", ValidationRequest(("a.md",)), state, exit_code,
        ValidationContext(),
    )
    assert result.exit_code == exit_code


@pytest.mark.parametrize(
    ("state", "exit_code"),
    [
        (AggregateState.VALID, 1),
        (AggregateState.INVALID, 0),
        (AggregateState.BLOCKED, 1),
        (AggregateState.VALID, 3),
        (AggregateState.VALID, 64),
        (AggregateState.VALID, 4),
    ],
)
def test_result_rejects_incoherent_or_execution_exit_codes(
    state: AggregateState, exit_code: int
) -> None:
    with pytest.raises(ValueError, match="exit_code|execution-level|requires"):
        ValidationResult(
            "0.2.0", "0.2.0", ValidationRequest(("a.md",)), state, exit_code,
            ValidationContext(),
        )
