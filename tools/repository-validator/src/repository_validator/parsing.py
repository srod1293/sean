"""Safe parser boundaries for later controlled validation packages."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

import yaml

from .models import ParsedArtifact, SourceLocation


class ParsingError(ValueError):
    """Raised when source cannot be interpreted safely."""


class DuplicateKeyError(ParsingError):
    """Raised when YAML contains a duplicate mapping key."""

    def __init__(self, message: str, line: int | None = None, column: int | None = None) -> None:
        super().__init__(message)
        self.line = line
        self.column = column


class DuplicateKeySafeLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate mapping keys."""


def _construct_unique_mapping(
    loader: DuplicateKeySafeLoader, node: yaml.MappingNode, deep: bool = False
) -> dict[Any, Any]:
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            mark = key_node.start_mark
            raise DuplicateKeyError(
                f"Duplicate YAML key: {key!r}",
                line=mark.line + 1,
                column=mark.column + 1,
            )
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
    front_matter_start_line: int | None = None
    markdown_body_start_line: int = 1


def is_front_matter_delimiter(line: str) -> bool:
    return line.rstrip("\r\n") == "---"


def decode_source(source: bytes) -> str:
    try:
        return source.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ParsingError("Source is not valid UTF-8.") from exc


def separate_front_matter(text: str) -> SourceDocument:
    """Separate an optional leading YAML block without enforcing policy."""

    lines = text.splitlines(keepends=True)
    if not lines or not is_front_matter_delimiter(lines[0]):
        return SourceDocument(text=text, front_matter_text=None, markdown_body=text)
    for index, line in enumerate(lines[1:], start=1):
        if is_front_matter_delimiter(line):
            return SourceDocument(
                text=text,
                front_matter_text="".join(lines[1:index]),
                markdown_body="".join(lines[index + 1 :]),
                front_matter_start_line=2,
                markdown_body_start_line=index + 2,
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


def metadata_key_locations(yaml_text: str, start_line: int = 1) -> dict[str, SourceLocation]:
    locations: dict[str, SourceLocation] = {}
    try:
        root = yaml.compose(yaml_text, Loader=DuplicateKeySafeLoader)
    except yaml.YAMLError as exc:
        raise ParsingError("YAML is malformed or unsafe.") from exc
    if root is None:
        return locations
    if not isinstance(root, yaml.MappingNode):
        raise ParsingError("Expected a YAML mapping.")
    for key_node, _value_node in root.value:
        key = key_node.value
        if isinstance(key, str) and key not in locations:
            locations[key] = SourceLocation(
                line=start_line + key_node.start_mark.line,
                column=key_node.start_mark.column + 1,
            )
    return locations


def parse_artifact(path: str, absolute_path: Any, source: bytes) -> ParsedArtifact:
    text = decode_source(source).lstrip("\ufeff")
    document = separate_front_matter(text)
    metadata: Mapping[str, Any] = {}
    locations: dict[str, SourceLocation] = {}
    order: tuple[str, ...] = ()
    if document.front_matter_text is not None:
        metadata = safe_load_mapping(document.front_matter_text)
        locations = metadata_key_locations(
            document.front_matter_text,
            start_line=document.front_matter_start_line or 1,
        )
        order = tuple(str(key) for key in metadata.keys())
    return ParsedArtifact(
        path=path,
        absolute_path=absolute_path,
        text=text,
        front_matter_text=document.front_matter_text,
        markdown_body=document.markdown_body,
        metadata=metadata,
        metadata_order=order,
        field_locations=locations,
        front_matter_start_line=document.front_matter_start_line,
        markdown_body_start_line=document.markdown_body_start_line,
    )
