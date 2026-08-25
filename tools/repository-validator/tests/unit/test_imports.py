import json
from pathlib import Path

import repository_validator
from repository_validator import (
    cli, engine, models, parsing, registries, repository, reporting, schema_validation,
)
from repository_validator.rules import ai_system, family, paths


def test_package_imports_and_version() -> None:
    assert repository_validator.__version__ == "0.5.0"
    assert all((cli, engine, models, parsing, registries, repository, reporting, schema_validation, ai_system, family, paths))


def test_json_schemas_parse() -> None:
    schema_dir = Path(__file__).resolve().parents[2] / "schemas"
    for path in sorted(schema_dir.glob("*.json")):
        assert isinstance(json.loads(path.read_text(encoding="utf-8")), dict)


def test_package_does_not_import_career_wrapper() -> None:
    package_root = Path(__file__).resolve().parents[2] / "src" / "repository_validator"
    source = "\n".join(
        path.read_text(encoding="utf-8") for path in package_root.glob("*.py")
    )
    assert "career-log-wrapper" not in source
    assert "career_log_wrapper" not in source
