"""Deterministic stdout-oriented reporting primitives."""

from __future__ import annotations

import json
import re
from pathlib import PurePosixPath, PureWindowsPath
from typing import Any

from .models import ExecutionFailure, ValidationResult


def normalize_display_path(value: str | None) -> str | None:
    if value is None:
        return None
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*://", value):
        return value
    windows_path = PureWindowsPath(value)
    posix_path = PurePosixPath(value)
    if windows_path.is_absolute() or posix_path.is_absolute():
        name = windows_path.name if windows_path.is_absolute() else posix_path.name
        return f"<absolute-path>/{name or '<root>'}"
    return value.replace("\\", "/")


def _redacted_result_dict(result: ValidationResult) -> dict[str, Any]:
    payload = result.to_dict(include_runtime=False)
    payload["request"]["targets"] = [
        normalize_display_path(target) for target in payload["request"]["targets"]
    ]
    for finding in payload["findings"]:
        finding["path"] = normalize_display_path(finding["path"])
    return payload


def render_json(result: ValidationResult | ExecutionFailure) -> str:
    if isinstance(result, ExecutionFailure):
        return json.dumps(result.to_dict(), ensure_ascii=False, indent=2, sort_keys=True)
    return json.dumps(
        _redacted_result_dict(result),
        ensure_ascii=False,
        indent=2,
        sort_keys=True,
    )


def render_console(result: ValidationResult | ExecutionFailure) -> str:
    if isinstance(result, ExecutionFailure):
        return (
            "repository-validator execution failure\n"
            f"exit-code: {result.exit_code}\n"
            f"{result.code}: {result.message}"
        )
    payload = _redacted_result_dict(result)
    lines = [
        f"repository-validator {payload['validator_version']}",
        f"state: {payload['aggregate_state']}",
        f"exit-code: {payload['exit_code']}",
        f"compatibility: {payload['request']['compatibility_mode']}",
        "foundation-only: " + str(payload["context"]["foundation_only"]).lower(),
        "repository-compatible: "
        + str(payload["readiness"]["repository_compatible"]).lower(),
        "repository-validated: "
        + str(payload["readiness"]["repository_validated_status"]),
        "publication-eligibility: null",
    ]
    for finding in payload["findings"]:
        location = finding["path"] or "<validator>"
        lines.append(
            f"{finding['severity']} {finding['code']} {location}: "
            f"{finding['message']}"
        )
    counts = payload["counts"]
    lines.append(
        "counts: " + ", ".join(f"{name}={counts[name]}" for name in sorted(counts))
    )
    return "\n".join(lines)
