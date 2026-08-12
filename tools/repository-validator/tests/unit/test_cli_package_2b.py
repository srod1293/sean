import json
from pathlib import Path

import pytest

from repository_validator.cli import main


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "artifacts" / "package-2b"


def test_cli_validates_one_file_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate", str(FIXTURES / "valid-canonical.md"), "--format", "json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["schema_version"] == "0.2.0"
    assert payload["validator_version"] == "0.4.2"
    assert payload["aggregate_state"] == "valid"
    assert payload["readiness"]["repository_validated_status"] == "not-evaluated"


def test_cli_accepts_strict_compatibility(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate", str(FIXTURES / "valid-canonical.md"), "--compatibility", "strict"]) == 0
    assert "compatibility: strict" in capsys.readouterr().out


def test_cli_misuse_still_exits_64(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["validate"])
    assert exc.value.code == 64
    assert "error:" in capsys.readouterr().err
