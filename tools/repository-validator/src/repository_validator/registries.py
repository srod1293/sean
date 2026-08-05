"""Interfaces for future subordinate registry projections."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

from .models import AuthorityReference, RegistryProjectionMetadata
from .parsing import ParsingError, safe_load_mapping


class RegistryLoadError(ValueError):
    """Raised when a requested projection cannot be loaded safely."""


def read_registry_mapping(path: Path) -> Mapping[str, Any]:
    """Read one explicitly requested projection without repository scans."""

    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise RegistryLoadError("Registry projection is unreadable.") from exc
    try:
        return safe_load_mapping(text)
    except ParsingError as exc:
        raise RegistryLoadError("Registry projection is malformed or unsafe.") from exc


def extract_projection_metadata(
    mapping: Mapping[str, Any],
) -> RegistryProjectionMetadata:
    """Extract foundation metadata without interpreting governed entries."""

    required = ("registry_name", "schema_version", "projection_version", "owner")
    missing = [
        name
        for name in required
        if not isinstance(mapping.get(name), str) or not mapping[name].strip()
    ]
    raw_authorities = mapping.get("authorities")
    if missing or not isinstance(raw_authorities, list) or not raw_authorities:
        raise RegistryLoadError("Registry projection metadata is incomplete.")

    authorities: list[AuthorityReference] = []
    for raw in raw_authorities:
        if (
            not isinstance(raw, dict)
            or set(raw) - {"governing_id", "path", "section", "expected_version", "owner"}
            or not isinstance(raw.get("path"), str)
            or not raw["path"].strip()
        ):
            raise RegistryLoadError("Registry authority metadata is malformed.")
        for name in ("governing_id", "section", "expected_version", "owner"):
            value = raw.get(name)
            if value is not None and (not isinstance(value, str) or not value.strip()):
                raise RegistryLoadError(
                    f"Registry authority field {name!r} must be a nonblank string or null."
                )
        authorities.append(
            AuthorityReference(
                governing_id=raw.get("governing_id"),
                path=raw["path"],
                section=raw.get("section"),
                expected_version=raw.get("expected_version"),
                owner=raw.get("owner"),
            )
        )

    return RegistryProjectionMetadata(
        registry_name=mapping["registry_name"],
        schema_version=mapping["schema_version"],
        projection_version=mapping["projection_version"],
        owner=mapping["owner"],
        authorities=tuple(authorities),
    )
