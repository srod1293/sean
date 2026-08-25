import json
from pathlib import Path

import pytest

import repository_validator.cli as cli
from repository_validator.cli import main


def test_help_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert "repository validator" in capsys.readouterr().out.lower()


def test_version_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == "0.5.0"


def test_capabilities_identifies_architecture_4a(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert main(["capabilities"]) == 0
    output = capsys.readouterr().out
    assert "architecture-family-adapter-4a" in output
    assert "repository-context-discovery-foundation-5a" in output
    assert "current-tree-canonical-path-validation-5c" in output
    assert "current-tree-ai-system-package-validation-4b" in output
    assert "substantive-rules-installed: true" in output
    assert "repository-wide" not in output
    assert "AIS" not in output
    assert "ledger" not in output
    assert "publication-eligibility validation" not in output
    assert "--scan" not in output


def test_capabilities_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["capabilities", "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["foundation_only"] is False
    assert payload["substantive_rules_installed"] is True


def test_validate_blocks_missing_target(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    target = tmp_path / "must-not-be-read.md"
    assert not target.exists()
    assert main(["validate", str(target)]) == 2
    output = capsys.readouterr().out.lower()
    assert "state: blocked" in output
    assert "repository-compatible: false" in output
    assert "repository-validated: not-evaluated" in output
    assert "publication-eligibility: null" in output
    assert not target.exists()


def test_validate_json_validates_real_file(capsys: pytest.CaptureFixture[str]) -> None:
    fixture = Path(__file__).resolve().parents[1] / "fixtures" / "artifacts" / "package-2b" / "valid-canonical.md"
    assert main(["validate", str(fixture), "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["aggregate_state"] == "valid"
    assert payload["exit_code"] == 0
    assert payload["readiness_claims"] == []
    assert payload["publication_eligibility"] is None


def test_cli_misuse_exits_64(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["validate"])
    assert exc.value.code == 64
    assert "error:" in capsys.readouterr().err


def test_public_repository_validation_command_is_not_exposed(
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["repository"])
    assert exc.value.code == 64
    assert "invalid choice" in capsys.readouterr().err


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
