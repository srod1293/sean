# Repository Validator

Version 0.1.0 is the Phase 4 Workstream 3 Package 1 foundation. It is not a
production validator and contains no substantive validation rules, governed
registry data, family adapters, repository-aware checks, compatibility
enforcement, or publication eligibility implementation.

Python is the sole executable rule-engine authority. The PowerShell script at
scripts/validate-repository.ps1 is only a pass-through launcher: it supplies
the Package 1 source path, forwards arguments and output, and returns the
Python process exit code unchanged. Existing PowerShell validation tools remain
temporary legacy and migration utilities; they are not authority for this
validator.

## Authority

The foundation is governed by:

- phase-4-workstream-3-validator-modernization-decision-log.md;
- phase-4-workstream-3-validator-modernization-implementation-specification.md;
- docs/architecture/03-metadata-standard.md;
- docs/architecture/04-relationship-model.md;
- docs/architecture/05-repository-standards.md;
- docs/architecture/06-retrieval-strategy.md;
- docs/architecture/07-platform-adapter-model.md;
- docs/architecture/08-governance-model.md; and
- docs/ai-systems/ai-system-specification-standard.md.

The tool creates no separate architecture authority. Machine-readable schemas
in this package describe foundation interfaces only and do not establish
repository policy or controlled values.

## Local development

Use Python 3.11 in an isolated environment outside the repository:

    $validatorVenv = Join-Path $env:TEMP 'repository-validator-pkg1'
    py -3.11 -m venv $validatorVenv
    & "$validatorVenv\Scripts\python.exe" -m pip install -e "tools/repository-validator[test]"

Smoke commands:

    & "$validatorVenv\Scripts\python.exe" -m repository_validator --help
    & "$validatorVenv\Scripts\python.exe" -m repository_validator --version
    & "$validatorVenv\Scripts\python.exe" -m repository_validator capabilities
    & "$validatorVenv\Scripts\python.exe" -m repository_validator validate README.md
    .\scripts\validate-repository.ps1 --help

Run tests with:

    & "$validatorVenv\Scripts\python.exe" -m pytest tools/repository-validator/tests

## Foundation guarantees and limitations

- Output goes to stdout by default; Package 1 has no report-writing command.
- Validation performs no network access and no implicit Git operation.
- Validation does not read or modify the requested target in Package 1.
- The provisional validate command returns a blocked result and exit code 2.
- It does not claim validity, repository compatibility, repository validation,
  publication eligibility, production readiness, or publication readiness.
- Parser and registry modules expose safe loading boundaries for later packages
  but enforce no canonical metadata or governed registry values.
- Later controlled packages may add governed projections, rules, family and
  repository adapters, publication eligibility, fixtures, and pilot evidence.
