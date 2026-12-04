# Repository Validator

Version 0.5.0 contains the Phase 4 Workstream 3 Package 2B validator,
Architecture Family Adapter 4A, Phase 5A repository-context discovery
foundation, bounded Phase 5B internal current-tree duplicate live-ID
validation, bounded Phase 5C internal current-tree canonical-path validation,
and bounded Priority 4B internal current-tree AI System package validation.
The public CLI validates one explicitly requested artifact against the governed
projection set, using the released structural, universal core metadata,
controlled-value, semantic-version, scoped compatibility, and Architecture-
family required-field rules.

Python is the sole executable rule-engine authority. The PowerShell script at
`scripts/validate-repository.ps1` remains a pass-through launcher only.
Existing PowerShell validation tools remain temporary legacy and migration
utilities; they are not authority for this validator.

## Authority

Package 2B consumes the governed Package 2A projections:

- `tools/repository-validator/registries/rules.yaml`;
- `tools/repository-validator/registries/controlled-values.yaml`;
- `tools/repository-validator/registries/artifact-families.yaml`; and
- `tools/repository-validator/registries/compatibility.yaml`.

Canonical Markdown remains normative. The validator creates no separate
architecture authority. `docs/architecture/repository-metadata-standard.md`
remains noncanonical migration provenance and is not used as validator
authority.

## Implementation provenance

- [Workstream 3 Validator modernization decision log](phase-4-workstream-3-validator-modernization-decision-log.md)
- [Workstream 3 Validator modernization implementation specification](phase-4-workstream-3-validator-modernization-implementation-specification.md)

## Local development

Use Python 3.11 or later in an isolated environment outside the repository:

    $validatorVenv = Join-Path $env:TEMP 'repository-validator-pkg2b'
    py -3.11 -m venv $validatorVenv
    & "$validatorVenv\Scripts\python.exe" -m pip install -e "tools/repository-validator[test]"

Smoke commands:

    & "$validatorVenv\Scripts\python.exe" -m repository_validator --help
    & "$validatorVenv\Scripts\python.exe" -m repository_validator --version
    & "$validatorVenv\Scripts\python.exe" -m repository_validator capabilities
    & "$validatorVenv\Scripts\python.exe" -m repository_validator validate README.md
    & "$validatorVenv\Scripts\python.exe" -m repository_validator validate README.md --compatibility strict --format json
    .\scripts\validate-repository.ps1 --help

Run tests with:

    $env:PYTHONDONTWRITEBYTECODE = '1'
    & "$validatorVenv\Scripts\python.exe" -m pytest -p no:cacheprovider tools/repository-validator/tests

## Package 2B, Architecture 4A, Phase 5, and Priority 4B guarantees and limitations

- Output goes to stdout by default; no report file is written.
- Validation performs no network access and no implicit Git operation.
- Validation reads one explicitly requested file and does not scan the repository.
- Architecture-family validation runs only for Package 2A allowlisted
  Architecture artifacts.
- Architecture Family Adapter 4A validates `owner`, `version`, and
  `canonical_path` for allowlisted Architecture family members.
- Phase 5A repository-context discovery is internal foundation behavior only.
- Phase 5A consumes exact registered paths from `artifact-families.yaml` and
  does not infer managed status from front matter, directory, or extension.
- Phase 5A does not expose public repository-wide validation.
- Phase 5B duplicate live-ID validation is internal/API-level behavior only and
  does not expose a public repository-wide command.
- Phase 5C canonical-path validation is internal/API-level behavior only and
  does not expose a public repository-wide command.
- Priority 4B AI System package validation is internal/API-level behavior only
  and does not expose a public repository-wide command.
- Priority 4B package validation checks deterministic package structure and
  AI System Specification metadata/path consistency only.
- Priority 4B package validation does not allocate IDs, require Knowledge Files
  where they were not justified, validate prose relationships, or evaluate
  production deployment state.
- Current compatibility mode is the default; strict mode rejects approved
  warning-only legacy forms with `VAL-COMPAT-002`.
- `repository-compatible` is evaluated only within completed Package 2B layers.
- `repository-validated` is not evaluated.
- `publication_eligibility` remains `null`.
- AIS package checks are bounded to current-tree package consistency.
  Namespace allocation, relationship validation, link validation, historical
  ledger behavior, publication, migration, template, and CI behavior remain
  deferred.
