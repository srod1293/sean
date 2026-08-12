"""Small, closed JSON-schema subset for Package 2A projections."""

from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Any, Mapping


SUPPORTED_KEYWORDS = frozenset(
    {
        "type", "required", "properties", "additionalProperties", "items",
        "minItems", "minLength", "enum", "const", "pattern",
    }
)
ANNOTATION_KEYWORDS = frozenset({"$schema", "$id", "title", "description"})


@dataclass(frozen=True, slots=True)
class SchemaIssue:
    path: str
    keyword: str
    message: str

    def sort_key(self) -> tuple[str, str, str]:
        return (self.path, self.keyword, self.message)


class UnsupportedSchemaError(ValueError):
    """Raised when a schema exceeds the approved Package 2A subset."""


APPROVED_TYPES = frozenset({"array", "boolean", "integer", "null", "number", "object", "string"})


def _schema_error(path: str, keyword: str) -> UnsupportedSchemaError:
    return UnsupportedSchemaError(f"Invalid schema operand for {keyword} at {path}.")


def _check_schema(schema: Mapping[str, Any], path: str = "$") -> None:
    unsupported = set(schema) - SUPPORTED_KEYWORDS - ANNOTATION_KEYWORDS
    if unsupported:
        raise UnsupportedSchemaError(
            f"Unsupported schema keyword at {path}: {sorted(unsupported)[0]}"
        )
    expected = schema.get("type")
    if expected is not None:
        values = [expected] if isinstance(expected, str) else expected
        if (not isinstance(values, list) or not values or
                any(not isinstance(value, str) or value not in APPROVED_TYPES for value in values) or
                len(values) != len(set(values))):
            raise _schema_error(path, "type")
    required = schema.get("required", [])
    if (not isinstance(required, list) or
            any(not isinstance(name, str) or not name for name in required) or
            len(required) != len(set(required))):
        raise _schema_error(path, "required")
    properties = schema.get("properties", {})
    if not isinstance(properties, dict) or any(not isinstance(name, str) or not name for name in properties):
        raise _schema_error(path, "properties")
    for name, child in properties.items():
        if not isinstance(child, dict):
            raise _schema_error(f"{path}.properties.{name}", "properties")
        _check_schema(child, f"{path}.properties.{name}")
    items = schema.get("items")
    if items is not None:
        if not isinstance(items, dict):
            raise _schema_error(path, "items")
        _check_schema(items, f"{path}.items")
    if "additionalProperties" in schema and type(schema["additionalProperties"]) is not bool:
        raise _schema_error(path, "additionalProperties")
    for keyword in ("minItems", "minLength"):
        if keyword in schema and (type(schema[keyword]) is not int or schema[keyword] < 0):
            raise _schema_error(path, keyword)
    if "enum" in schema and (not isinstance(schema["enum"], list) or not schema["enum"]):
        raise _schema_error(path, "enum")
    if "pattern" in schema:
        if not isinstance(schema["pattern"], str):
            raise _schema_error(path, "pattern")
        try:
            re.compile(schema["pattern"])
        except re.error as exc:
            raise _schema_error(path, "pattern") from exc


def _matches_type(value: Any, expected: str) -> bool:
    checks = {
        "array": lambda: isinstance(value, list),
        "boolean": lambda: type(value) is bool,
        "integer": lambda: type(value) is int,
        "null": lambda: value is None,
        "number": lambda: type(value) in {int, float},
        "object": lambda: isinstance(value, dict),
        "string": lambda: isinstance(value, str),
    }
    return expected in checks and checks[expected]()


def validate_schema(value: Any, schema: Mapping[str, Any]) -> tuple[SchemaIssue, ...]:
    """Validate without coercion, defaults, mutation, or reference resolution."""

    _check_schema(schema)
    issues: list[SchemaIssue] = []

    def visit(item: Any, rule: Mapping[str, Any], path: str) -> None:
        expected = rule.get("type")
        if expected is not None:
            types = (expected,) if isinstance(expected, str) else tuple(expected)
            if not any(_matches_type(item, candidate) for candidate in types):
                issues.append(SchemaIssue(path, "type", "Value has an invalid type."))
                return
        if "const" in rule and item != rule["const"]:
            issues.append(SchemaIssue(path, "const", "Value does not match the required constant."))
        if "enum" in rule and item not in rule["enum"]:
            issues.append(SchemaIssue(path, "enum", "Value is not in the approved enumeration."))
        if isinstance(item, dict):
            required = rule.get("required", [])
            properties = rule.get("properties", {})
            for name in required:
                if name not in item:
                    issues.append(SchemaIssue(f"{path}.{name}", "required", "Required property is missing."))
            if rule.get("additionalProperties") is False:
                for name in set(item) - set(properties):
                    issues.append(SchemaIssue(f"{path}.{name}", "additionalProperties", "Unknown property is not permitted."))
            for name in set(item) & set(properties):
                visit(item[name], properties[name], f"{path}.{name}")
        if isinstance(item, list):
            if len(item) < rule.get("minItems", 0):
                issues.append(SchemaIssue(path, "minItems", "Array contains too few items."))
            if "items" in rule:
                for index, child in enumerate(item):
                    visit(child, rule["items"], f"{path}[{index}]")
        if isinstance(item, str):
            if len(item) < rule.get("minLength", 0):
                issues.append(SchemaIssue(path, "minLength", "String is too short."))
            pattern = rule.get("pattern")
            if pattern is not None and re.fullmatch(pattern, item) is None:
                issues.append(SchemaIssue(path, "pattern", "String does not match the required pattern."))

    visit(value, schema, "$")
    return tuple(sorted(issues, key=SchemaIssue.sort_key))
