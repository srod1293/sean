---
title: Phase 4 Workstream 3 Validator Modernization Implementation Specification
id:
object_type: reference
status: review
version: "1.0.0"
---

# Phase 4 — Workstream 3 Validator Modernization Implementation Specification

## 1. Purpose

This document specifies the planned implementation of the Phase 4 — Workstream 3 repository validator. It translates the approved Workstream 3 governance decisions into an actionable component, contract, testing, migration, and validation plan.

This is an implementation specification, not an architecture standard. It is subordinate to existing canonical authorities and `phase-4-workstream-3-validator-modernization-decision-log.md`. Implementation has not begun or completed through this document, and this step creates no executable artifact.

## 2. Scope

Workstream 3 will plan and later implement a central, non-mutating repository validator consisting of a Python library and CLI, a pass-through PowerShell launcher, governed registry projections, an append-only identifier-allocation ledger contract, family adapters, repository-aware checks, publication-eligibility checks, deterministic output, fixtures, tests, documentation, and a controlled pilot.

Initial managed-family implementation covers architecture artifacts and AI System Specifications. Compatibility behavior will support approved legacy forms without adding them to permanent canonical registries. Existing scripts remain temporarily available but do not govern canonical results.

This documentation step creates only this specification and its associated decision log.

## 3. Governing Authorities and Precedence

The planned implementation must conform to:

1. `ARC-MET-001` — `docs/architecture/03-metadata-standard.md`, version `"2.1.0"`.
2. `ARC-REL-001` — `docs/architecture/04-relationship-model.md`, version `"1.2.0"`.
3. `ARC-REP-001` — `docs/architecture/05-repository-standards.md`.
4. `ARC-RET-001` — `docs/architecture/06-retrieval-strategy.md`.
5. `ARC-ADP-001` — `docs/architecture/07-platform-adapter-model.md`, version `"1.1.0"`.
6. `ARC-GOV-001` — `docs/architecture/08-governance-model.md`.
7. `docs/ai-systems/ai-system-specification-standard.md`, version `"1.0.0"`.
8. `docs/ai-systems/README.md`.
9. `AIS-CAREER-001` — `docs/ai-systems/career-development/career-development-ai-system-specification-v1.0.0.md`, version `"1.0.0"`.
10. `phase-4-repository-implementation-decision-log.md`.
11. `phase-4-workstream-1-closeout-report.md`.
12. `phase-4-workstream-2-closeout-report.md`.
13. `phase-4-workstream-3-validator-modernization-decision-log.md` for the approved implementation choices recorded in Workstream 3.

Canonical Markdown remains normative. The approved decision log governs Workstream 3 implementation choices. Machine-readable registries are executable projections rather than independent authorities. Code must not invent governance, controlled values, namespaces, family rules, or exceptions. Any direct contradiction between implementation needs and a governing authority requires impact analysis, governance review, and approval before implementation continues.

`docs/architecture/repository-metadata-standard.md` remains noncanonical migration provenance and must not supply executable rules.

## 4. Objectives

The implementation must provide:

- one non-mutating validation system;
- five validation layers: structural, registry, repository, family, and publication;
- canonical and explicitly scoped compatibility behavior;
- stable findings using `VAL-<CATEGORY>-<NNN>` identifiers;
- `INFO`, `WARNING`, `ERROR`, and `BLOCKING` severities;
- deterministic exit codes and aggregate states;
- deterministic human-readable console and machine-readable JSON results;
- explicit managed-family discovery through a governed registry;
- repository-aware live-ID, ledger, namespace, path, link, and relationship checks;
- publication eligibility validation without publication actions;
- current and strict compatibility modes;
- offline structural and registry validation separated from repository-aware execution;
- fixtures and automated unit and integration tests;
- an approved pilot spanning canonical, transitional, family, and supporting-document cases; and
- controlled migration from fragmented PowerShell validators and audits.

## 5. Non-Goals

Workstream 3 does not implement or authorize:

- artifact generation;
- metadata repair or automatic normalization;
- ID assignment or ledger mutation;
- lifecycle mutation;
- relationship population or invention;
- index or navigation updates;
- staging, committing, pushing, merging, publishing, tagging, or releasing;
- automatic Git fetch or pull;
- template modernization or placeholder expansion;
- repository-wide metadata migration;
- deletion of legacy utilities during initial implementation;
- network-dependent syntax or contract validation;
- creation of a validator ADR or architecture ID; or
- use of Workstream records as competing canonical architecture authority.

## 6. Approved Implementation Contract

The authoritative detail for these choices is recorded in `phase-4-workstream-3-validator-modernization-decision-log.md`.

| Decision | Approved implementation contract |
|---|---|
| Primary runtime | Python 3 library and CLI; PowerShell launcher is pass-through only |
| Registry model | Versioned YAML projections cite and remain subordinate to canonical Markdown |
| Findings and exits | Stable `VAL-<CATEGORY>-<NNN>` IDs; four severities; exit codes `0`, `1`, `2`, `3`, and `64` |
| Family discovery | Explicit governed roots, matchers, exclusions, fields, relationships, placeholders, publication requirements, owner, and authority |
| Historical non-reuse | Append-only allocation ledger is the sole historical allocation authority |
| Compatibility | Separate scoped registry with current and strict modes |
| Readiness warnings | Only explicitly approved warnings may coexist with `repository-validated` |
| Reports | Stdout by default; files require an explicit caller-provided path |
| Existing scripts | Time-bounded noncanonical retention pending parity, documentation, and approval |
| Architecture record | Workstream records only; no ADR or validator architecture ID |

Implementation must preserve these consequences:

- Python is the only executable rule-engine authority.
- A missing, malformed, or authority-drifted projection blocks applicable validation.
- Released and retired rule numbers are never reused.
- Front matter or location alone does not establish managed-family status.
- Current-tree scanning detects duplicate live IDs.
- The ledger, not Git history, governs assignment and historical non-reuse.
- Repository-validated identity claims remain blocked until an approved ledger baseline exists.
- The validator never creates, updates, repairs, or deletes ledger entries.
- Unapproved warnings prevent a `repository-validated` claim even when exit code `0` is returned.
- Validation writes no report unless explicitly requested.
- Publication workflows remain outside validator execution.

## 7. Target Repository Structure

No part of this structure is created during this documentation step. It is the proposed implementation boundary for later approved phases:

```text
tools/repository-validator/
├── README.md
├── pyproject.toml
├── src/
│   └── repository_validator/
│       ├── __init__.py
│       ├── cli.py
│       ├── engine.py
│       ├── models.py
│       ├── parsing.py
│       ├── repository.py
│       ├── compatibility.py
│       ├── publication.py
│       ├── reporting.py
│       ├── registries.py
│       ├── rules/
│       │   ├── __init__.py
│       │   ├── structural.py
│       │   ├── registry.py
│       │   ├── identity.py
│       │   ├── paths.py
│       │   ├── relationships.py
│       │   ├── links.py
│       │   └── publication.py
│       └── families/
│           ├── __init__.py
│           ├── architecture.py
│           └── ai_system_specification.py
├── registries/
│   ├── rules.yaml
│   ├── controlled-values.yaml
│   ├── artifact-families.yaml
│   ├── namespaces.yaml
│   ├── domain-tokens.yaml
│   ├── relationships.yaml
│   ├── compatibility.yaml
│   └── id-allocations.yaml
├── schemas/
│   ├── validation-result.schema.json
│   └── registry-projection.schema.json
└── tests/
    ├── fixtures/
    ├── unit/
    └── integration/

scripts/
└── validate-repository.ps1
```

**Component responsibilities**

| Component | Responsibility | Inputs | Outputs | Mutability |
|---|---|---|---|---|
| `cli.py` | Parse commands, modes, layers, formats, and explicit report paths | CLI arguments | Exit code and rendered result | None by default |
| `engine.py` | Orchestrate requested layers and aggregate readiness | Parsed artifacts, registries, repository context | Validation result | None |
| `models.py` | Define findings, locations, severities, aggregate states, and context | Internal values | Typed models | None |
| `parsing.py` | Parse line-one YAML and Markdown while preserving order and locations | File bytes/text | Parsed document or parsing findings | None |
| `repository.py` | Discover files and supply local repository context | Repository root and family registry | Read-only repository index | None |
| `compatibility.py` | Apply current or strict compatibility treatment | Parsed values and compatibility registry | Findings and canonical interpretation | None |
| `publication.py` | Evaluate publication eligibility | Artifact, package, approval context | Publication findings | None |
| `reporting.py` | Render deterministic console, JSON, and requested reports | Validation result | Stdout or explicit path | Explicit report only |
| `registries.py` | Load, validate, cross-check, and cite projections | Registry files and authorities | Registry context or blocking/configuration result | None |
| `rules/` | Implement cross-family structural, registry, identity, path, relationship, link, and publication rules | Parsed artifacts and contexts | Findings | None |
| `families/` | Apply registered architecture and AI-system requirements | Classified artifacts | Family findings | None |
| `registries/` | Project approved rules and controlled data | Canonical authorities | Executable configuration | Append-only only where separately governed |
| `schemas/` | Define registry and JSON-result structure | YAML/JSON documents | Schema-validation result | None |
| `tests/` | Verify contracts, determinism, non-mutation, modes, and pilot behavior | Synthetic and controlled repository fixtures | Test results | Temporary test locations only |
| PowerShell launcher | Locate and invoke the Python CLI; preserve stdout, stderr, and exit code | Pass-through arguments | Unaltered Python result | None |

**Required CLI modes**

The later CLI must support, at minimum:

- single-file validation;
- family validation;
- repository validation;
- publication-eligibility validation;
- offline validation;
- current compatibility mode;
- strict compatibility mode;
- human-readable console output;
- JSON output to stdout; and
- explicit optional report output.

No mode may fetch, pull, stage, commit, push, publish, assign IDs, repair metadata, or update registries.

**Required validation layers**

| Layer | Scope | Repository context | Required outcome behavior |
|---|---|---|---|
| Structural | YAML and Markdown syntax, duplicate keys, core order, scalar/list shapes | Not required | Errors invalidate; unavailable input blocks |
| Registry | Controlled values, namespace syntax, versions, field vocabulary, compatibility forms | Not required for static projections | Canonical violations error; approved compatibility may warn |
| Repository | Live-ID uniqueness, ledger allocation, paths, links, targets, duplicate authority | Required | Missing required context blocks repository readiness |
| Family | Architecture and AI-system fields, routing, filenames, placeholders, relationship constraints | Partly required | Family violations error; explicit draft exceptions may warn |
| Publication | Lifecycle, complete mandatory data, approval evidence, unresolved content, package controls | Required | Any unresolved requirement prevents eligibility |

**Identifier allocation ledger contract**

Before the ledger is created, implementation planning must define:

- repository location and file ownership;
- projection and schema versions;
- immutable entry identity;
- identifier;
- artifact family;
- assigned managed object identity;
- assignment authority;
- assignment date;
- current disposition;
- source approval evidence;
- permitted append-only change process;
- baseline review and approval procedure;
- duplicate, reassignment, deletion, and mutation findings; and
- baseline candidates including `ARC-MET-001`, `ARC-REL-001`, `ARC-ADP-001`, and `AIS-CAREER-001`.

The ledger is not populated by this specification. Until an approved baseline exists, historical non-reuse and repository-validated identity claims return a blocking result.

**Deterministic result contract**

Every finding must include rule ID, severity, layer, repository-relative path, location when available, field when applicable, concise message, governing authority, and remediation. Results must distinguish `valid`, `valid-with-warnings`, `invalid`, and `blocked`.

Exit behavior is fixed:

- `0`: valid or valid with warnings;
- `1`: one or more errors;
- `2`: required context unavailable;
- `3`: validator, registry, or internal configuration failure; and
- `64`: invalid CLI usage.

Artifact and finding order must be stable. Absolute user paths, credentials, sensitive values, and URL secrets must not appear in normal results. Runtime timestamps and environment details must be isolated from deterministic comparison content.

**Test and pilot contract**

Implementation must include synthetic fixtures for canonical, transitional, warning, invalid, blocked, relationship, ID, path, placeholder, family, and publication cases. Unit tests must cover parsing, registries, rules, aggregation, output, redaction, and exits. Integration tests must cover offline execution, local repository context, ledger absence and baseline behavior, family discovery, PowerShell pass-through, non-mutation, and deterministic output.

The first pilot should include tracked representatives of `ARC-MET-001`, `ARC-REL-001`, `ARC-ADP-001`, the AI System Specification Standard, `AIS-CAREER-001`, a learning record, a source note, an applied-learning record, a template, and supporting Markdown. Pilot interpretation requires a frozen validator version, frozen projections, expected-result review, and Repository Owner approval.

**Migration and delivery gates**

Implementation should proceed through controlled packages for registry contracts, core engine and CLI, family rules, repository-aware rules, publication eligibility, fixtures/tests, pilot evidence, documentation, and closeout. Existing PowerShell scripts remain in place until their checks have documented parity or a separately approved retained purpose.

No final package may be staged or committed until automated tests, non-mutation verification, deterministic-output verification, pilot review, legacy-script disposition review, and Repository Owner approval have completed.

## 8. Runtime and Dependency Contract

The primary runtime should be a supported Python 3 release, initially Python 3.12 or later within the Python 3 series. The exact minimum version must be pinned in `pyproject.toml` before implementation and used consistently in local tests and later automation.

Dependency management must be isolated under `tools/repository-validator/`; it must not reuse or alter `tools/career-log-wrapper/requirements.txt`. Runtime dependencies should be limited to the Python standard library plus one pinned YAML parser that preserves mapping order and can reject duplicate keys. `pytest` is the approved test runner and belongs in the validator's development dependency group.

Basic structural, registry, family, and local repository validation must require no network access. The local Git CLI may be invoked only to discover repository context requested by the caller. It must not fetch, pull, modify refs, stage, commit, push, or contact a remote.

The PowerShell wrapper may locate the approved Python interpreter, invoke the Python CLI with the caller's arguments, stream stdout and stderr unchanged, and return the Python process exit code. It must contain no rule, registry, result transformation, report-writing default, or independent repository operation.

## 9. Core Domain Model

| Model | Required responsibility |
|---|---|
| `ValidationRequest` | Requested paths, layers, mode, family filter, output format, explicit report path, repository root, and deterministic-output options |
| `ValidationContext` | Loaded authorities, projections, repository availability, Git context, compatibility mode, ledger-baseline state, and execution metadata |
| `ParsedArtifact` | Repository-relative path, source bytes, YAML order and values, Markdown structure, locations, parse state, and discovered family |
| `ArtifactFamily` | Family key, authority, roots, matchers, exclusions, object types, fields, relationships, placeholders, publication rules, and owner |
| `Finding` | Rule ID, severity, layer, path, location, field, message, authority, remediation, and readiness-warning permission |
| `RuleDefinition` | Stable ID, category, description, default severity, authority, applicability, remediation, release state, and deprecation data |
| `AuthorityReference` | Governing ID when available, path, section, expected authority version, and owner |
| `RegistryProjection` | Registry name, projection version, owner, authority references, entries, schema version, and drift status |
| `CompatibilityException` | Legacy form, canonical treatment, scope, rule ID, severity, readiness permission, owner, effective period or exit criteria, and removal authority |
| `IdentifierAllocation` | Immutable ledger allocation fields, disposition, optional supersession, and approved notes |
| `RelationshipEdge` | Source ID, normalized relationship type, target ID, original representation, field location, and applicable constraints |
| `ValidationResult` | Schema and validator versions, request summary, aggregate state, layers completed, contexts, artifacts, findings, counts, readiness claims, and publication eligibility |
| `ReadinessClaim` | Claim name, granted state, completed layers, permitted warnings, denial findings, and evidence |
| `PublicationEligibility` | Eligible state, evaluated candidate or package, lifecycle evidence, approval evidence, blocking findings, and explicit statement that no publication action occurred |

Models must be immutable after result construction where practical. Serialization must preserve stable field names and deterministic ordering.

## 10. Validation Layers

### 10.1 Structural Validation

- **Inputs:** File bytes and requested parsing options.
- **Context:** No repository, Git, ledger, or network context required.
- **Checks:** Existence and readability; YAML delimiter on line 1; closing delimiter; valid YAML; duplicate keys; tabs; field-name syntax; core order; scalar/list/mapping shapes; dates; Markdown fence balance.
- **Exclusions:** Controlled-value authority, ID uniqueness, relationship targets, publication approval.
- **Severity:** Malformed syntax and duplicate keys are `ERROR`; missing or unreadable requested input is `BLOCKING`.
- **Blocked behavior:** Report the unavailable input without claiming later layers ran.
- **Output:** Parsed artifact or structural findings with source locations.
- **Readiness relationship:** Required for `repository-compatible` and every later claim.

### 10.2 Registry Validation

- **Inputs:** Structurally parsed metadata and validated registry projections.
- **Context:** Canonical authorities and projections; no repository scan required.
- **Checks:** Object types, lifecycle, field vocabulary, version syntax, namespace syntax, relationship names, projection drift, and approved compatibility forms.
- **Exclusions:** Current-tree uniqueness, ledger allocation, path existence, relationship-target existence.
- **Severity:** Unsupported canonical values are `ERROR`; approved transitional forms may be `WARNING`; unavailable or drifted authority is `BLOCKING`; malformed registry configuration is exit-code `3` territory.
- **Blocked behavior:** Stop affected downstream rules and identify the projection or authority.
- **Output:** Registry findings and canonical interpretations where an approved compatibility entry permits one.
- **Readiness relationship:** Required for both repository readiness claims.

### 10.3 Repository Validation

- **Inputs:** Parsed managed artifacts, family classification, validated projections, repository root, live-ID index, allocation ledger, and local Git context when requested.
- **Context:** Local repository required; network and remote synchronization are not required.
- **Checks:** Duplicate live IDs, approved ledger allocation, non-reuse, namespace assignment, canonical paths, filenames, version/path alignment, relative links, relationship targets, competing authority, and repository routing.
- **Exclusions:** Remote freshness, publication actions, automatic ledger repair.
- **Severity:** Confirmed violations are `ERROR`; missing repository or approved ledger baseline is `BLOCKING`.
- **Blocked behavior:** Earlier layers remain reportable, but `repository-validated` is denied.
- **Output:** Repository findings, completed-context evidence, and readiness inputs.
- **Readiness relationship:** Must complete without errors or blocking findings for `repository-validated`.

### 10.4 Family Validation

- **Inputs:** Parsed artifact, resolved `ArtifactFamily`, controlled registries, and repository context where a family rule requires it.
- **Context:** Static family checks may run offline; routing and target checks require repository context.
- **Checks:** Required and optional fields, architecture fields, AIS fields, domain-token mapping, filename patterns, placeholders, relationship fields, target-family constraints, draft exceptions, and family publication requirements.
- **Exclusions:** Rules for unregistered families and supporting Markdown.
- **Severity:** Missing required canonical metadata is `ERROR`; explicitly approved noncanonical draft exceptions may warn; missing required context is `BLOCKING`.
- **Blocked behavior:** Identify the family rule and unavailable context.
- **Output:** Family findings and family-layer completion evidence.
- **Readiness relationship:** Required for managed-artifact readiness.

### 10.5 Publication Validation

- **Inputs:** A repository-validated artifact or package plus lifecycle, approval, and publication-policy evidence.
- **Context:** Full local repository context and approved publication evidence are required.
- **Checks:** Eligible lifecycle, mandatory metadata, ledger identity, canonical routing, unresolved placeholders, relationships, package boundary, approval evidence, and applicable publication controls.
- **Exclusions:** Staging, committing, pushing, releasing, or changing lifecycle.
- **Severity:** Any unresolved publication requirement is `ERROR`; absent required evidence is `BLOCKING`.
- **Blocked behavior:** Return ineligible with missing-evidence findings and take no action.
- **Output:** `PublicationEligibility` and supporting findings.
- **Readiness relationship:** Publication eligibility requires successful lower layers but remains separate from artifact lifecycle and package approval.

## 11. Finding Severity and Aggregate Results

- `INFO` records relevant evidence or scope without requiring remediation.
- `WARNING` records approved transitional or advisory behavior that does not itself invalidate the requested validation.
- `ERROR` records a confirmed rule violation with sufficient context.
- `BLOCKING` records that a requested validation could not complete because required context or evidence was unavailable.

Aggregate results are:

- `valid`: requested layers completed with no warning, error, or blocking finding;
- `valid-with-warnings`: requested layers completed with one or more warnings but no error or blocking finding;
- `invalid`: one or more errors exist;
- `blocked`: no error exists, but one or more blocking findings prevent completion.

If both `ERROR` and `BLOCKING` findings occur, the aggregate result is `invalid`, exit code `1`, while every blocking finding remains in the result. `INFO` never changes aggregate state. Warnings affect readiness separately under Section 21.

## 12. Exit-Code Contract

| Exit code | Meaning |
|---:|---|
| 0 | Valid or valid with warnings |
| 1 | Invalid because one or more errors occurred |
| 2 | Blocked because required validation context was unavailable |
| 3 | Validator, registry, schema, or internal configuration failure |
| 64 | Invalid command-line usage |

Precedence is deterministic: invalid CLI usage returns `64` before validation begins; an internal/configuration failure returns `3`; any validation `ERROR` returns `1` even when `BLOCKING` findings also exist; blocking without error returns `2`; otherwise return `0`.

## 13. Rule Identifier Contract

Released rules use `VAL-<CATEGORY>-<NNN>`, where category is an approved uppercase code and number is a zero-padded stable sequence. Repository Architecture owns cross-family categories; family owners propose family rules subject to approval. Released IDs and retired numbers are never reused. A rule's meaning may be clarified but not silently broadened. Deprecation records its replacement and effective version.

Initial proposed categories and catalog:

| Rule ID | Proposed rule |
|---|---|
| `VAL-YAML-001` | YAML opening delimiter is not line 1 |
| `VAL-YAML-002` | YAML closing delimiter is missing |
| `VAL-YAML-003` | YAML is malformed |
| `VAL-YAML-004` | YAML key is duplicated |
| `VAL-MD-001` | Markdown fence is unbalanced |
| `VAL-META-001` | Universal core order is invalid |
| `VAL-META-002` | Required core field is missing |
| `VAL-META-003` | Required field is blank without an approved draft exception |
| `VAL-META-004` | Optional field is unsupported or empty |
| `VAL-REG-001` | Object type is unsupported |
| `VAL-REG-002` | Legacy object type is accepted through compatibility |
| `VAL-REG-003` | Lifecycle value is unsupported |
| `VAL-REG-004` | Legacy lifecycle requires migration |
| `VAL-VER-001` | Semantic version is invalid |
| `VAL-VER-002` | Legacy two-part version is accepted through compatibility |
| `VAL-VER-003` | Filename and metadata versions differ |
| `VAL-ID-001` | Required ID is blank |
| `VAL-ID-002` | ID syntax is invalid |
| `VAL-ID-003` | Namespace is unapproved |
| `VAL-ID-004` | Live ID is duplicated |
| `VAL-ID-005` | ID allocation is absent from the approved ledger |
| `VAL-ID-006` | ID is reassigned or reused |
| `VAL-ID-007` | Ledger entry was deleted or an immutable field changed |
| `VAL-PATH-001` | Canonical path is invalid |
| `VAL-PATH-002` | Canonical path does not match repository location |
| `VAL-PATH-003` | Filename violates the family pattern |
| `VAL-REL-001` | Relationship representation is unsupported |
| `VAL-REL-002` | Relationship target is missing |
| `VAL-REL-003` | Relationship target family or type is invalid |
| `VAL-REL-004` | Relationship uses a path or filename instead of a stable ID |
| `VAL-REL-005` | Same relationship is duplicated in nested and flat forms |
| `VAL-REL-006` | Required reciprocal relationship is missing |
| `VAL-LINK-001` | Relative link target is missing |
| `VAL-FAM-001` | Artifact family cannot be resolved |
| `VAL-FAM-002` | Artifact matches multiple families |
| `VAL-FAM-101` | Architecture-family field is missing |
| `VAL-FAM-201` | AI-system required field is missing |
| `VAL-FAM-202` | AIS domain token is invalid |
| `VAL-FAM-203` | AI-system relationship field is unsupported |
| `VAL-FAM-204` | Generated AI-system specification contains a placeholder |
| `VAL-PUB-001` | Lifecycle is ineligible for publication |
| `VAL-PUB-002` | Mandatory publication metadata is unresolved |
| `VAL-PUB-003` | Required approval evidence is unavailable |
| `VAL-COMPAT-001` | Legacy core order is readable during current compatibility |
| `VAL-COMPAT-002` | Strict mode rejects a warning-only legacy form |
| `VAL-CTX-001` | Repository context is unavailable |
| `VAL-CTX-002` | Approved allocation-ledger baseline is unavailable |
| `VAL-CTX-003` | Canonical authority version drift is detected |

The catalog remains proposed until registry creation is separately authorized and reviewed.

## 14. Registry Projection Contract

Every projection must declare `registry_name`, `schema_version`, `projection_version`, `owner`, and one or more authority references containing governing ID when available, path, section, and expected authority version. Entries must be deterministically ordered and validated before rule execution.

Startup must confirm projection schema, unique keys, authority existence, cited section, expected version, cross-registry references, and ownership. Missing authority or authority-version drift produces `BLOCKING`; malformed projection or schema configuration returns exit code `3`. There is no silent fallback to embedded defaults.

## 15. Controlled-Value Registry

The permanent projection contains only canonical values:

- Object types: `architecture`, `standard`, `framework`, `guide`, `template`, `prompt`, `source-note`, `learning-record`, `applied-learning-record`, `reference`, `index`, and `ai-system-specification`.
- Lifecycle: `draft`, `review`, `approved`, `published`, and `archived`.

Legacy object types, statuses, and version forms belong only in `compatibility.yaml`. The controlled-value registry must cite `ARC-MET-001` sections 13, 15, and 17 and may not add inferred synonyms.

## 16. Artifact-Family Registry

Managed-family discovery uses an explicit family registry with governed path matchers and exclusions.

Initial entries are:

- **Architecture:** governed root `docs/architecture/`; registered canonical architecture paths; canonical types permitted by the architecture contract; required `owner`, `version`, and `canonical_path`; nested relationships supported; canonical authority `ARC-MET-001` with related architecture standards.
- **AI System Specification:** governed root `docs/ai-systems/<domain>/`; filename pattern `<system-name>-ai-system-specification-v<version>.md`; type `ai-system-specification`; required `owner`, `version`, `domain`, `system_name`, and `canonical_path`; approved flat relationship fields; authority `docs/ai-systems/ai-system-specification-standard.md`.

Each entry must define roots, include patterns, exclusions, canonical types, fields, relationship fields, placeholders, publication requirements, owner, and authority. Supporting READMEs, navigation notes, generated reports, temporary working material, and other Markdown remain excluded unless explicitly registered or promoted. Front matter alone does not establish family membership.

## 17. Namespace and Domain-Token Registries

The namespace registry defines syntax, owning family, assignment authority, number format, and ledger requirement. Initial governed namespaces are projected only from approved authorities. For AI System Specifications, syntax is `AIS-<DOMAIN>-<NUMBER>` with a three-digit number.

The only initial approved domain-token mapping is:

```text
CAREER → career-development
```

No other domain token may be inferred from paths or existing text. Unknown tokens are errors until approved through governance and projected from the cited authority.

## 18. Append-Only ID Allocation Ledger

The planned authoritative ledger path is:

`tools/repository-validator/registries/id-allocations.yaml`

Every allocation requires:

- `id`;
- `namespace`;
- `artifact_family`;
- `object_title`;
- `canonical_path`;
- `assigned_object_identity`;
- `assignment_authority`;
- `assignment_date`;
- `lifecycle_at_assignment`;
- `current_disposition`;
- `superseded_by`, when applicable; and
- `notes`, when approved.

Approved ledger dispositions are `active`, `superseded`, `archived`, and `retired`. Ledger disposition records allocation history and is not artifact lifecycle.

Immutable fields are `id`, `namespace`, `artifact_family`, `assigned_object_identity`, `assignment_authority`, and `assignment_date`. An entry is never deleted. Disposition, canonical path, title, supersession, and approved notes may change only through a reviewed append-only event or history-preserving representation defined by the ledger schema; prior values remain auditable. No identifier may be reassigned or reused.

The validator reads but never creates, updates, repairs, or deletes ledger content. Baseline creation is a separate governed procedure: inventory all governed live IDs, reconcile identity and authority evidence, review collisions and gaps, include at least `ARC-MET-001`, `ARC-REL-001`, `ARC-ADP-001`, and `AIS-CAREER-001`, obtain Repository Owner approval, and commit the approved baseline in a controlled package. All governed IDs—not only the minimum four—must be evaluated for baseline population.

Until an approved baseline exists, ledger-dependent repository identity checks return `BLOCKING`. Current-tree scanning independently reports duplicate live IDs. Git history is not the authoritative non-reuse source.

## 19. Relationship Registry and Normalization

The registry projects vocabulary, direction, reciprocal expectations, allowed representations, source/target constraints, and authority. Parsing normalizes every relationship into a `RelationshipEdge` without rewriting source files.

Nested architecture relationships remain supported. Approved AI-system flat fields are `knowledge_dependencies`, `behavior_dependencies`, `platform_adapters`, `related_systems`, `supersedes`, and `superseded_by`. Targets must be stable managed-artifact IDs, not paths or filenames. The same edge expressed in nested and flat forms is an error. Missing targets, invalid target families, unsupported fields, and required reciprocal gaps receive distinct findings. Unresolved targets are omitted rather than invented.

## 20. Compatibility Registry

Each entry defines legacy form, canonical treatment, applicable family/path scope, rule ID, severity, readiness-warning permission, owner, effective period or measurable exit criteria, and removal authority. Compatibility entries never appear in permanent canonical registries.

`current` mode applies approved warning-only exceptions. `strict` mode disables warning-only legacy acceptance and evaluates target canonical rules. `--compatibility-report` lists exercised exceptions, scopes, owners, and exit criteria. Severity may not be promoted, demoted, or removed silently; changes require impact analysis, fixture updates, decision/specification updates where applicable, and approval.

## 21. Readiness Claims

`repository-compatible` requires all requested structural and registry-independent family checks to complete without `ERROR` or `BLOCKING`. It does not claim uniqueness, routing, relationship targets, ledger allocation, or publication authority.

`repository-validated` requires structural, registry, repository, and applicable family layers to complete; no `ERROR` or `BLOCKING`; an approved ledger baseline for identity claims; and only warnings explicitly marked as permitted for this readiness state. Each permitted warning must be recorded. Any unapproved warning denies the claim even when exit code is `0`.

Publication eligibility is separate. Package approval does not change artifact lifecycle, and validator success does not authorize publication.

## 22. CLI Contract

Planned patterns include:

```text
repository-validator file <path> [--offline] [--compatibility current|strict]
repository-validator family <family> [<path>...] [--compatibility current|strict]
repository-validator repository [--root <path>] [--compatibility current|strict]
repository-validator publication <path> [--evidence <path>]
repository-validator compatibility-report [--family <family>]
```

Common options include `--format console|json`, `--report <explicit-path>`, `--layers <list>`, `--root <path>`, `--deterministic`, `--no-color`, and `--version`. Invalid combinations return `64`. JSON defaults to stdout. No command performs repair, ID assignment, lifecycle changes, index updates, Git mutation, network access, or publication.

## 23. PowerShell Wrapper Contract

Permitted behavior:

- resolve its own location and repository-relative validator path;
- select the documented Python command;
- pass every argument unchanged;
- stream stdout and stderr unchanged; and
- return the Python exit code unchanged.

Prohibited behavior:

- implement or override rules;
- parse or transform findings;
- choose compatibility exceptions;
- normalize files;
- write reports without an explicit caller path;
- invoke Git independently;
- fetch, pull, stage, commit, push, publish, or modify the ledger; or
- convert a failing Python result into success.

Wrapper pass-through tests must compare arguments, stdout, stderr, and every approved exit code.

## 24. Output and Reporting Contract

Console output identifies aggregate state, layer, severity, rule ID, repository-relative path, location, field, message, authority, and remediation, followed by deterministic counts. JSON is the canonical machine-readable output. Optional Markdown reports contain the same findings and evidence without becoming authority.

Stdout is the default. A file is written only when `--report <path>` is supplied. No default repository report directory exists. Artifact order is normalized-path order; findings sort by path, location, severity order, and rule ID. Deterministic mode excludes timestamps and volatile environment data from the comparison payload.

Absolute user paths, credentials, tokens, URL queries, sensitive content, and full field values are redacted. Safe repository-relative paths and approved identifiers may be shown.

## 25. JSON Result Schema

Required top-level fields are:

- `schema_version`;
- `validator_version`;
- `request`;
- `aggregate_state`;
- `exit_code`;
- `layers_requested`;
- `layers_completed`;
- `compatibility_mode`;
- `repository_context`;
- `authority_versions`;
- `registry_projections`;
- `artifacts`;
- `findings`;
- `counts`;
- `readiness_claims`;
- `publication_eligibility`; and
- `execution_metadata`.

Findings use the model in Section 9. `execution_metadata` is isolated so deterministic payload tests can exclude timestamps, elapsed time, host, and runtime paths. Schema changes follow semantic versioning and compatibility review.

## 26. Repository Context Contract

The repository adapter accepts an explicit root or discovers the nearest local Git root without changing directories globally. It may read HEAD, branch, tracked/untracked state, local refs, and files needed for requested checks. It does not require an upstream for basic repository validation.

It must not fetch, pull, contact a remote, update refs, stage, commit, reset, switch branches, or inspect credentials. Missing Git permits offline layers but blocks requested Git-dependent checks. Remote parity is outside the default validator contract and requires a separate authorized workflow.

## 27. Publication Eligibility Contract

Publication validation checks that all lower required layers passed, identity is ledger-backed, lifecycle is eligible, mandatory metadata is resolved, placeholders are absent, relationships and routing are valid, approval evidence is present, and the requested package boundary is consistent.

It returns eligible, ineligible, or blocked evidence only. It never changes status, creates a package, stages, commits, pushes, opens a pull request, releases, publishes, or invokes the Career wrapper. Publication execution remains separately authorized.

## 28. Test and Fixture Specification

Fixture groups must include:

- **Canonical:** valid core order, controlled values, architecture artifact, AI System Specification, nested relationship, flat relationship, publication candidate.
- **Warnings:** legacy order, legacy object type, legacy lifecycle, quoted two-part version, approved noncanonical blank ID.
- **Invalid:** missing/duplicate core fields, malformed YAML, unsupported type/lifecycle, blank canonical ID, invalid SemVer, duplicate live ID, unknown namespace, invalid domain token, broken canonical path, filename/version mismatch, duplicate relationship representation, missing/invalid target, unsupported optional field, generated placeholder, publication-blocking metadata.
- **Blocked:** missing repository, missing authority, projection drift, absent/unapproved ledger baseline, missing approval evidence.
- **Internal failure:** malformed registry/schema, duplicate rule ID, invalid cross-registry reference.
- **CLI misuse:** missing command/path, invalid option combinations, unsupported format; expect `64`.
- **Deterministic output:** stable artifact/finding order, timestamp isolation, redaction, byte-stable normalized JSON.
- **Non-mutation:** before/after hashes, Git status, no report by default, no Git/network commands.
- **Ledger:** baseline absent, allocation present, duplicate allocation, deleted/mutated immutable entry, reassignment, valid disposition and supersession.
- **Wrapper:** argument/stdout/stderr/exit-code pass-through.
- **Compatibility:** same fixtures in `current` and `strict` modes plus compatibility report.
- **Scope:** governed artifact, excluded supporting Markdown, ambiguous family, unregistered front matter.

Unit tests cover models, parsing, registries, rules, aggregation, readiness, reporting, and redaction. Integration tests use temporary synthetic repositories and read-only pilot artifacts.

## 29. Initial Pilot Specification

| Pilot artifact | Purpose | Expected classification |
|---|---|---|
| `docs/architecture/03-metadata-standard.md` | Canonical metadata authority and nested relationships | Managed architecture; valid subject to projections and ledger baseline |
| `docs/architecture/04-relationship-model.md` | Vocabulary and directionality | Managed architecture; valid subject to ledger baseline |
| `docs/architecture/07-platform-adapter-model.md` | Architecture fields and adapter authority | Managed architecture; valid subject to ledger baseline |
| `docs/ai-systems/ai-system-specification-standard.md` | Explicit noncanonical blank-ID exception | Managed family standard; valid with approved warning, not repository-validated identity |
| `docs/ai-systems/career-development/career-development-ai-system-specification-v1.0.0.md` | AIS family, `CAREER`, routing, and version | Managed AI-system specification; valid subject to ledger baseline |
| `docs/career-development/training/2026/2026-07-28-gemini-omni-google-flow-ai-avatar-video-workflow.md` | Legacy learning-record shape | Managed legacy pilot; warnings or blocked family scope pending family registry |
| `docs/career-development/source-notes/2026-07-25-codex-browser-and-computer-use-source-note.md` | Legacy source-note status | Managed legacy pilot; compatibility warning expected |
| `docs/career-development/applied-learning/2026-07-28-customer-display-image-investigation-and-school-discount-follow-up.md` | `needs-review` migration | Managed legacy pilot; compatibility warning expected |
| `templates/career-development/training-lesson-template.md` | Placeholder policy | Governed template candidate; placeholder handling expected, family registration required |
| `docs/career-development/README.md` | Supporting-document exclusion | Supporting Markdown; excluded/informational |

Expected results must be frozen after registry and fixture approval. The pilot must run in current and strict compatibility modes and must not modify any artifact.

## 30. Legacy PowerShell Transition Plan

| Script/component | Classification | Planned disposition |
|---|---|---|
| `scripts/validate-career-development-v2.2.ps1` | Repository-aware, network-dependent, report-writing domain validator | Migrate useful checks; remove implicit-fetch behavior from replacement; retain until parity approval |
| `scripts/review-architecture-metadata.ps1` | Read-only architecture audit with report output | Migrate rule concepts; deprecate after architecture-family parity |
| `scripts/audit-metadata-adoption.ps1` | Repository-wide discovery audit with report output | Reuse scope evidence; retain as migration inventory until family discovery is approved |
| `scripts/validate-relative-links.ps1` | Repository-wide link checker with report output | Migrate link resolution; deprecate after cross-platform parity |
| `scripts/audit-knowledge-architecture.ps1` | Historical inventory/report utility | Retain only if a separate inventory purpose remains documented |
| `scripts/apply-career-development-metadata-wave1.ps1` | Mutating migration utility with dry-run reports and backups | Keep outside validator; retain only for documented migration provenance/use |
| Three `apply-career-development-metadata-wave1.ps1.before-*.bak` files | Historical script backups | Unsuitable for execution; cleanup deferred and separately approved |
| `scripts/apply-metadata-standard-v1.ps1` | Historical mutating metadata utility | Never reuse as validator; eventual disposition requires approval |
| `scripts/review-repository-readmes.ps1` | README audit with report output | Keep separate from validator core |
| `scripts/review-readme-candidates.ps1` | README planning report utility | Keep separate/historical |
| `scripts/create-readme-decision-sheet.ps1` | README planning report utility | Keep separate/historical |
| `scripts/implement-readme-from-plan.ps1` | Mutating README implementation utility | Exclude from validator and retain only for separately authorized use |

No existing script is canonical validator authority. Deprecation or removal requires parity evidence, replacement documentation, and Repository Owner approval.

## 31. Security and Non-Mutation Requirements

The validator must treat repository content as untrusted input; bound parsing resources; avoid executing Markdown, YAML tags, commands, links, or embedded code; reject unsafe YAML object construction; and prevent path traversal outside the requested root.

Default operation must not write files, change metadata, assign IDs, alter lifecycle, populate relationships, update indexes, modify the ledger, create backups, create reports, invoke network access, or mutate Git. Explicit report output must use the exact caller path and must not overwrite an existing file unless an explicit future overwrite option is separately approved.

Outputs redact secrets, absolute user paths, sensitive field content, URL query data, and environment values. Logs contain only safe paths, hashes, rule IDs, and result codes. Tests verify no repository-state change.

## 32. Performance and Scalability

Correctness, authority checks, and deterministic results take precedence over speed. The engine should parse each file once, cache validated projections, index live IDs and paths in one repository pass, and normalize relationships after identity indexing.

Initial targets are a single-file response under one second and a typical repository scan within ten seconds on a supported local development system, excluding environment startup and explicitly requested report writing. Tests should use generous non-flaky ceilings. Parallel parsing may be considered later only if ordering and diagnostics remain deterministic.

## 33. Error Handling and Internal Failures

Validation findings describe repository artifacts or missing requested context and use exits `0`, `1`, or `2`. Execution failures describe validator defects or unusable configuration and return `3`. CLI misuse returns `64`.

Unexpected exceptions must be caught at the CLI boundary, assigned a safe correlation identifier, redact sensitive data, and return `3` without a misleading validation claim. A malformed registry, schema mismatch, duplicate released rule ID, or impossible internal state is an internal/configuration failure. One malformed artifact is normally a validation error and must not crash validation of unrelated requested artifacts.

## 34. Implementation Phases

1. **Registry contracts:** finalize schemas, authority metadata, rule catalog, family entries, compatibility design, and ledger procedure.
2. **Core engine and CLI:** implement models, parsing, orchestration, exits, and stdout output.
3. **Structural/registry rules:** implement canonical and compatibility checks with fixtures.
4. **Family adapters:** implement architecture and AI-system requirements.
5. **Repository-aware checks:** implement discovery, live IDs, ledger reading, paths, links, and relationships.
6. **Publication eligibility:** implement evidence-only publication checks.
7. **Pilot and transition:** execute ten-artifact pilot, compare legacy scripts, and record disposition evidence.
8. **Documentation and closeout:** finalize README, validation records, package review, and Workstream closeout.

Each phase requires its tests and non-mutation gate before the next phase. Ledger-dependent readiness remains blocked until baseline approval.

## 35. Commit Strategy

Use four controlled packages after implementation authorization:

1. Registry schemas, projection definitions, rule catalog, and approved ledger baseline procedure or baseline package as separately authorized.
2. Core engine, CLI, reporting, structural/registry rules, and PowerShell wrapper.
3. Family, repository, compatibility, relationship, ledger-reading, and publication-eligibility adapters.
4. Fixtures, tests, pilot evidence, transition documentation, and closeout records.

Each commit requires an explicit boundary, passing tests, `git diff --check`, staged-diff review, rollback point, and human approval. Ledger baseline content may require its own separately approved commit if baseline review is not synchronized with Package 1.

## 36. Recovery and Branch Plan

The completed Workstream 2 branch `test/career-development-v2.2-raw-source` must not be used for Workstream 3 implementation.

The Workstream 3 documentation checkpoint consists of exactly:

- `phase-4-workstream-3-validator-modernization-decision-log.md`; and
- `phase-4-workstream-3-validator-modernization-implementation-specification.md`.

Before a dedicated implementation branch is created, this two-file checkpoint must pass each separate gate in order:

1. human package review;
2. Repository Owner approval;
3. commit-package review;
4. staging and final staged-diff review;
5. commit;
6. push to the approved remote branch; and
7. remote verification confirming the documentation-checkpoint commit and local/remote parity.

Only after those gates pass may the approved implementation branch `feature/workstream-3-validator-modernization` be created, and it must be created from the remotely verified documentation-checkpoint commit. Branch creation and branch-state verification are separate from implementation authorization. Creating or verifying the branch does not authorize Package 1 implementation. Package 1 requires a separate explicit implementation instruction after branch creation and verification.

Keep `stash@{0}` intact. Keep `docs/architecture/repository-metadata-standard.md` untracked, unchanged, excluded from the documentation checkpoint and later implementation packages, and limited to noncanonical migration provenance. It must not supply validator rules.

Controlled commits remain the primary implementation recovery points. No new stash should be created unless necessary to preserve unrelated pre-existing work. The existing stash may be removed only after its previously documented safe-removal conditions are satisfied and the Repository Owner explicitly approves removal.

## 37. Dependencies

Implementation-blocking dependencies:

- documentation approval and explicit implementation authorization;
- dedicated branch approval;
- Python version and packaging approval;
- pinned safe YAML parser;
- projection schemas and ownership;
- initial rule catalog approval;
- family registry boundary approval; and
- compatibility entries and readiness-warning permissions.

Pilot-blocking dependencies:

- implemented and tested five-layer engine;
- approved projections;
- approved allocation-ledger schema, location, procedure, and baseline;
- synthetic fixture suite;
- expected pilot classifications;
- PowerShell wrapper parity; and
- Repository Owner approval to interpret pilot results.

The ledger baseline is not required to start structural-engine coding, but it is required for repository-validated identity claims and the complete pilot gate.

## 38. Risks and Mitigations

### 38.1 Blocking Risks

- **Missing ledger baseline:** block identity readiness; mitigate through approved baseline procedure before pilot completion.
- **Authority drift:** block affected validation; update projections only through reviewed authority alignment.
- **Unapproved family scope:** do not infer managed status; approve initial entries first.

### 38.2 Governance Risks

- **Projection becomes competing authority:** require citations, versions, owners, and startup drift checks.
- **Rule semantics change silently:** enforce immutable IDs and documented deprecation.
- **Workstream record treated as architecture:** preserve explicit subordinate status and cite canonical sources directly.

### 38.3 Migration Risks

- **Legacy scripts disagree:** run parity comparisons and retain them temporarily.
- **Compatibility becomes permanent:** require owner, exit criteria, removal authority, and strict mode.
- **Legacy artifacts overfail:** use scoped current-mode warnings without weakening canonical writers.

### 38.4 Operational Risks

- **Reports dirty worktree:** stdout default and explicit file paths only.
- **Platform differences:** Python core, normalized paths, and cross-platform tests.
- **Large scans slow:** one-pass indexes and cached projections without sacrificing correctness.

### 38.5 Security Risks

- **Unsafe YAML or path traversal:** safe loader, bounded parsing, and root containment.
- **Secret disclosure:** redaction and safe exception handling.
- **Unintended Git/network mutation:** command allowlist, mocks, and non-mutation integration tests.

### 38.6 Deferred Risks

- Templates and generated artifacts remain inconsistent until Workstream 4.
- Repository-wide legacy migration remains incomplete.
- Additional family standards, domain tokens, and namespaces remain ungoverned until approved.
- Historical script backups and stale reports remain until separate cleanup.

## 39. Acceptance Criteria

- Target package structure matches Section 7 and contains no unapproved executable authority.
- Python core is the sole rule engine; wrapper pass-through tests cover arguments, streams, and exits.
- All five layers can run independently where context permits and block accurately where it does not.
- Every released finding has stable ID, severity, authority, location, and remediation.
- Exit precedence exactly matches Section 12.
- All projections validate their schema, authority, version, owner, and cross-references.
- Permanent controlled registries contain only canonical values.
- Family discovery correctly includes architecture/AIS artifacts and excludes supporting Markdown.
- AIS validation recognizes only approved namespace rules and `CAREER → career-development`.
- Ledger reader enforces append-only allocations, immutable fields, dispositions, non-reuse, and baseline blocking without writing.
- Nested and flat relationships normalize correctly and duplicates/targets are validated.
- Current and strict compatibility modes produce expected fixture differences.
- Readiness claims deny unapproved warnings and all error/blocking states.
- CLI, console, JSON, optional Markdown, redaction, and deterministic sorting satisfy their contracts.
- Repository validation performs no implicit network or Git mutation.
- Publication validation returns eligibility evidence without publication action.
- All fixture groups pass, including internal failure, misuse, deterministic output, non-mutation, ledger, and wrapper cases.
- Ten-artifact pilot results match the approved expected classifications.
- Legacy-script parity and disposition evidence is reviewed.
- Documentation, tests, package boundaries, staged diff, and Repository Owner review pass before commit preparation.

## 40. Deferred Work

- **Workstream 4:** template standards, template modernization, builders, placeholder expansion, and artifact generation.
- **Migration work:** bulk metadata/lifecycle changes, ID assignment, relationship population, index updates, repository-wide cleanup, and compatibility removal.
- **Publication workflows:** staging, commits, pushes, pull requests, releases, tags, remote synchronization, and wrapper publication actions.
- **Future governance:** additional managed families, namespaces, domain tokens, optional fields, relationship constraints, warning permissions, and CI policy.
- **Maintenance:** deletion of legacy scripts or `.bak` files, stale-report correction, and deferred navigation cleanup.

## 41. Implementation Authorization Boundary

Approval of this implementation specification authorizes documentation-checkpoint preparation only. It does not authorize executable code, registries, schemas, fixtures, tests, wrappers, allocation-ledger creation or population, Package 1 implementation, or branch creation before checkpoint completion. It also does not authorize production use, publication, or release.

Implementation may begin only after all of these conditions are met:

1. the two-file documentation checkpoint passes human review;
2. Repository Owner approval is recorded;
3. the checkpoint is staged and passes final staged-diff review;
4. the checkpoint is committed;
5. the checkpoint is pushed to the approved remote branch;
6. the remote commit is verified;
7. local and remote are confirmed synchronized at the documentation-checkpoint commit;
8. `feature/workstream-3-validator-modernization` is created from that verified commit;
9. branch creation and branch state are validated; and
10. a separate explicit Package 1 implementation instruction is issued.

Each later controlled implementation package separately requires implementation, package validation, human review, commit-package review, staging review, commit, push, and remote verification. Completion of one package does not authorize the next package.

Compatibility severity changes require explicit approval. The allocation-ledger baseline requires explicit approval before repository-validated identity claims are permitted. Documentation approval must not be interpreted as implementation, production, publication, or release authorization.

## 42. Revision History

| Version | Status | Date | Summary |
|---|---|---|---|
| `"1.0.0"` | `review` | `2026-08-05` | Initial detailed Workstream 3 validator-modernization implementation specification based on the approved governance decisions |
