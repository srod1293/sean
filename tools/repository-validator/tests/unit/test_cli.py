import json
from pathlib import Path

import pytest

import repository_validator.cli as cli
from repository_validator.cli import main


def test_help_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert "foundation-only" in capsys.readouterr().out.lower()


def test_version_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == "0.1.0"


def test_capabilities_identifies_foundation_only(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert main(["capabilities"]) == 0
    output = capsys.readouterr().out
    assert "status: foundation-only" in output
    assert "substantive-rules-installed: false" in output


def test_capabilities_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["capabilities", "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["foundation_only"] is True
    assert payload["substantive_rules_installed"] is False


def test_validate_is_blocked_without_reading_target(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    target = tmp_path / "must-not-be-read.md"
    assert not target.exists()
    assert main(["validate", str(target)]) == 2
    output = capsys.readouterr().out.lower()
    assert "state: blocked" in output
    assert "repository-compatible" not in output
    assert "repository-validated" not in output
    assert "publication-eligible" not in output
    assert not target.exists()


def test_validate_json_is_blocked(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate", "README.md", "--format", "json"]) == 2
    payload = json.loads(capsys.readouterr().out)
    assert payload["aggregate_state"] == "blocked"
    assert payload["exit_code"] == 2
    assert payload["readiness_claims"] == []
    assert payload["publication_eligibility"] is None


def test_cli_misuse_exits_64(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["validate"])
    assert exc.value.code == 64
    assert "error:" in capsys.readouterr().err


def test_unexpected_internal_failure_is_safe(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fail(_request: object) -> None:
        raise RuntimeError(r"failure at C:\Users\person\secret.md")

    monkeypatch.setattr(cli, "validate", fail)
    assert main(["validate", "README.md"]) == 3
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "repository-validator: internal failure.\n"
    assert "Traceback" not in captured.err
    assert "Users" not in captured.err
