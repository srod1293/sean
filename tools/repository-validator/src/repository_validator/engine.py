"""Foundation engine that cannot produce a false validation success."""

from __future__ import annotations

from . import __version__
from .models import (
    AggregateState,
    Finding,
    Severity,
    ValidationContext,
    ValidationRequest,
    ValidationResult,
)

FOUNDATION_CAPABILITIES = (
    "typed-foundation-models",
    "deterministic-console-reporting",
    "deterministic-json-reporting",
    "safe-parser-interfaces",
    "registry-projection-interfaces",
)


def capabilities() -> dict[str, object]:
    return {
        "validator_version": __version__,
        "foundation_only": True,
        "substantive_rules_installed": False,
        "capabilities": list(FOUNDATION_CAPABILITIES),
        "limitations": [
            "Validation requests are blocked until later controlled packages install rules.",
            "No repository readiness or publication eligibility claim is available.",
        ],
    }


def validate(request: ValidationRequest) -> ValidationResult:
    """Return a deterministic blocked result without reading request targets."""

    finding = Finding(
        code="FOUNDATION-RULES-UNAVAILABLE",
        severity=Severity.BLOCKING,
        layer=None,
        message="Substantive validation rules are unavailable in Package 1.",
        remediation="Complete and approve a later controlled implementation package.",
    )
    return ValidationResult(
        schema_version="0.1.0",
        validator_version=__version__,
        request=request,
        aggregate_state=AggregateState.BLOCKED,
        exit_code=2,
        context=ValidationContext(capabilities=FOUNDATION_CAPABILITIES),
        findings=(finding,),
    )
