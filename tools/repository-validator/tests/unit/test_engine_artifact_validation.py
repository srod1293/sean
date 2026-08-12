from pathlib import Path

from repository_validator.engine import validate
from repository_validator.models import AggregateState, CompatibilityMode, ValidationRequest


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "artifacts" / "package-2b"


def test_aggregation_and_readiness_for_invalid_artifact() -> None:
    result = validate(ValidationRequest((str(FIXTURES / "multiple-findings-deterministic.md"),)))
    assert result.aggregate_state is AggregateState.INVALID
    assert result.exit_code == 1
    assert result.readiness.repository_compatible is False
    assert result.readiness.repository_validated is None
    assert result.publication_eligibility is None


def test_path_escape_is_blocked(tmp_path: Path) -> None:
    outside = tmp_path / "outside.md"
    outside.write_text("---\ntitle: Outside\nid: EX\nobject_type: standard\nstatus: draft\n---\n", encoding="utf-8")
    result = validate(ValidationRequest((str(outside),)))
    assert result.aggregate_state is AggregateState.BLOCKED
    assert result.exit_code == 2


def test_request_records_strict_mode() -> None:
    result = validate(
        ValidationRequest(
            (str(FIXTURES / "valid-canonical.md"),),
            compatibility_mode=CompatibilityMode.STRICT,
        )
    )
    assert result.request.compatibility_mode is CompatibilityMode.STRICT
