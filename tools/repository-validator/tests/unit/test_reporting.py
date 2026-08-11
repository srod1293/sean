import json

from repository_validator.engine import validate
from repository_validator.models import ValidationRequest
from repository_validator.reporting import normalize_display_path, render_console, render_json


def test_console_reporting_is_deterministic() -> None:
    result = validate(ValidationRequest(targets=("README.md",)))
    assert render_console(result) == render_console(result)
    assert "state: invalid" in render_console(result)
    assert "repository-validated: not-evaluated" in render_console(result)


def test_json_reporting_is_deterministic_and_redacts_absolute_path() -> None:
    result = validate(ValidationRequest(targets=(r"C:\Users\person\secret.md",)))
    first = render_json(result)
    second = render_json(result)
    assert first == second
    assert r"C:\Users" not in first
    assert json.loads(first)["request"]["targets"] == ["<absolute-path>/secret.md"]


def test_reporting_writes_no_file(tmp_path) -> None:
    before = tuple(tmp_path.iterdir())
    result = validate(ValidationRequest(targets=("missing.md",)))
    render_console(result)
    render_json(result)
    assert tuple(tmp_path.iterdir()) == before


def test_cross_platform_absolute_path_redaction() -> None:
    for value in (
        "/home/person/secret.md",
        "/Users/person/secret.md",
        r"C:\Users\person\secret.md",
        "C:/Users/person/secret.md",
        r"\\server\share\secret.md",
    ):
        assert normalize_display_path(value) == "<absolute-path>/secret.md"
    assert normalize_display_path("docs/architecture/03-metadata-standard.md") == (
        "docs/architecture/03-metadata-standard.md"
    )
    assert normalize_display_path("https://example.invalid/a.md") == (
        "https://example.invalid/a.md"
    )
