"""Safe parser boundaries for later controlled validation packages."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

import yaml


class ParsingError(ValueError):
    """Raised when source cannot be interpreted safely."""


class DuplicateKeyError(ParsingError):
    """Raised when YAML contains a duplicate mapping key."""


class DuplicateKeySafeLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate mapping keys."""


def _construct_unique_mapping(
    loader: DuplicateKeySafeLoader, node: yaml.MappingNode, deep: bool = False
) -> dict[Any, Any]:
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise DuplicateKeyError(f"Duplicate YAML key: {key!r}")
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


DuplicateKeySafeLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


@dataclass(frozen=True, slots=True)
class SourceDocument:
    text: str
    front_matter_text: str | None
    markdown_body: str


def decode_source(source: bytes) -> str:
    try:
        return source.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ParsingError("Source is not valid UTF-8.") from exc


def separate_front_matter(text: str) -> SourceDocument:
    """Separate an optional leading YAML block without enforcing policy."""

    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        return SourceDocument(text=text, front_matter_text=None, markdown_body=text)
    for index, line in enumerate(lines[1:], start=1):
        if line.rstrip("\r\n") == "---":
            return SourceDocument(
                text=text,
                front_matter_text="".join(lines[1:index]),
                markdown_body="".join(lines[index + 1 :]),
            )
    return SourceDocument(text=text, front_matter_text=None, markdown_body=text)


def safe_load_mapping(yaml_text: str) -> Mapping[str, Any]:
    """Safely load a mapping while rejecting duplicates and object tags."""

    try:
        loaded = yaml.load(yaml_text, Loader=DuplicateKeySafeLoader)
    except DuplicateKeyError:
        raise
    except yaml.YAMLError as exc:
        raise ParsingError("YAML is malformed or unsafe.") from exc
    if loaded is None:
        return {}
    if not isinstance(loaded, dict):
        raise ParsingError("Expected a YAML mapping.")
    return loaded
