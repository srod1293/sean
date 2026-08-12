---
title: Phase 4 Workstream 3 Validator Modernization Decision Log
id:
object_type: reference
status: approved
version: "1.0.0"
---

# Phase 4 — Workstream 3 Validator Modernization Decision Log

## 1. Purpose

This log records the ten Repository Owner-approved governance decisions that control Phase 4 — Workstream 3 validator-modernization implementation planning. It preserves implementation provenance and does not establish a competing canonical architecture authority.

Approval of these decisions does not mean validator implementation has begun or completed. No implementation artifact has been staged, committed, pushed, published, or released through this record.

## 2. Scope

This record governs Workstream 3 choices for runtime, executable registry projections, rule identifiers, severities, exit codes, managed-family discovery, historical identifier allocation, compatibility behavior, readiness warnings, report output, existing PowerShell utilities, and implementation-record authority.

It does not revise canonical standards, implement validator code, create executable registries, populate identifier allocations, modernize templates, migrate artifacts, or perform publication actions.

## 3. Governing Authorities

Workstream 3 remains subordinate to these tracked authorities and approved implementation records:

- `ARC-MET-001` — `docs/architecture/03-metadata-standard.md`, version `"2.1.0"`;
- `ARC-REL-001` — `docs/architecture/04-relationship-model.md`, version `"1.2.0"`;
- `ARC-REP-001` — `docs/architecture/05-repository-standards.md`;
- `ARC-RET-001` — `docs/architecture/06-retrieval-strategy.md`;
- `ARC-ADP-001` — `docs/architecture/07-platform-adapter-model.md`, version `"1.1.0"`;
- `ARC-GOV-001` — `docs/architecture/08-governance-model.md`;
- `docs/ai-systems/ai-system-specification-standard.md`, version `"1.0.0"`;
- `docs/ai-systems/README.md`;
- `AIS-CAREER-001` — `docs/ai-systems/career-development/career-development-ai-system-specification-v1.0.0.md`, version `"1.0.0"`;
- `phase-4-repository-implementation-decision-log.md`;
- `phase-4-workstream-1-closeout-report.md`; and
- `phase-4-workstream-2-closeout-report.md`.

`docs/architecture/repository-metadata-standard.md` is noncanonical migration provenance and is not an implementation authority.

## 4. Decision Method

The decisions were derived from the completed Workstream 3 repository-impact analysis, tested against the tracked governing sources, and approved by the Repository Owner on 2026-08-05. Options were evaluated for authority preservation, non-mutating behavior, deterministic validation, compatibility control, cross-platform operation, testability, migration risk, and separation from publication workflows.

## 5. Approved Decisions

### Decision 1 — Primary Runtime

- **Question:** Which runtime owns executable validator behavior?
- **Options considered:** PowerShell-only; Python-only; Python core with a thin PowerShell launcher.
- **Approved choice:** Python core with a thin PowerShell wrapper.
- **Exact approved decision statement:** Workstream 3 will implement the canonical repository validator as a Python 3 library and command-line application. A thin PowerShell launcher may be provided for Windows workflows, but it must not contain independent validation rules or alter validator results. Python is the sole executable rule-engine authority.
- **Rationale:** Python supports a cross-platform library, deterministic JSON, robust parsing, and automated tests while preserving a convenient Windows entry point.
- **Implementation consequences:** Validation rules live only in Python. The PowerShell launcher passes arguments and exit codes through unchanged.
- **Risks:** Wrapper drift or duplicated checks could create conflicting results.
- **Dependencies:** Approved Python version, packaging contract, YAML dependency, and test environment.
- **Blocks implementation:** Yes.
- **Validation implications:** Python results are authoritative; wrapper parity must be tested.

### Decision 2 — Machine-Readable Registry Model

- **Question:** How will executable controlled values and rules be represented without competing with Markdown authority?
- **Options considered:** Values embedded in code; direct runtime extraction from Markdown; versioned YAML projections.
- **Approved choice:** Versioned YAML projections subordinate to canonical Markdown.
- **Exact approved decision statement:** Workstream 3 will use versioned YAML registry projections for executable validation rules. Canonical Markdown standards remain normative. Every registry must identify its governing document, section, authority version, projection version, and owner. A projection may not introduce permanent values or rules absent from its cited authority. Authority or version drift must produce a blocking validator finding rather than silent fallback.
- **Rationale:** Projections are reviewable and executable while retaining canonical Markdown authority.
- **Implementation consequences:** Registry schemas require authority citations, version checks, ownership, and drift validation.
- **Risks:** Projection drift could block validation or falsely encode policy if review is weak.
- **Dependencies:** Approved registry schemas and verified authority versions.
- **Blocks implementation:** Yes.
- **Validation implications:** Missing, malformed, or drifted projections produce blocking or configuration findings.

### Decision 3 — Rule Identifiers, Severities, and Exit Codes

- **Question:** How will findings and process outcomes remain stable for people and automation?
- **Options considered:** Prose-only findings; unstable internal codes; stable governed identifiers with explicit severities and exit codes.
- **Approved choice:** Stable rule IDs and explicit exit codes.
- **Exact approved decision statement:** Released rules use `VAL-<CATEGORY>-<NNN>`. Severities are `INFO`, `WARNING`, `ERROR`, and `BLOCKING`. Exit codes are `0` for valid or valid with warnings, `1` for one or more errors, `2` when required context is unavailable, `3` for validator, registry, or internal configuration failure, and `64` for invalid CLI usage. Released rule identifiers and retired numbers must never be reused.
- **Rationale:** Stable contracts enable deterministic reports, tests, remediation, and controlled deprecation.
- **Implementation consequences:** Every finding requires a released rule ID, severity, authority citation, and remediation.
- **Risks:** Poor category allocation or later semantic reuse would undermine stability.
- **Dependencies:** Approved initial rule catalog and ownership process.
- **Blocks implementation:** Yes.
- **Validation implications:** Aggregate state and exit code are derived deterministically from findings and execution state.

### Decision 4 — Managed-Family Discovery

- **Question:** How does the validator distinguish managed artifacts from supporting Markdown?
- **Options considered:** Front matter alone; path inference alone; explicit family registry with matchers and exclusions.
- **Approved choice:** Explicit family registry with path matchers and exclusions.
- **Exact approved decision statement:** Managed artifact families will be discovered through a versioned family registry. Each family entry will define its governed roots, path and filename matchers, canonical object types, exclusions, required and optional metadata, relationship fields, placeholder policy, publication requirements, owner, and canonical authority. Front matter or path location alone will not establish managed-family status. Supporting Markdown remains outside validation unless explicitly registered or promoted.
- **Rationale:** Explicit registration prevents accidental expansion of governance scope.
- **Implementation consequences:** Discovery must resolve one family deterministically or report ambiguity.
- **Risks:** Incomplete matchers can omit managed artifacts; overlapping matchers can create ambiguity.
- **Dependencies:** Approved family entries for the initial pilot.
- **Blocks implementation:** Yes.
- **Validation implications:** Unregistered supporting Markdown is excluded, not treated as invalid managed content.

### Decision 5 — Historical Identifier Non-Reuse

- **Question:** What is the authority for historical identifier assignment and non-reuse?
- **Options considered:** Current-tree scan; Git history; append-only allocation ledger; hybrid history and ledger.
- **Approved choice:** Append-only allocation ledger only.
- **Exact approved decision statement:** Historical identifier non-reuse will be governed through an append-only allocation ledger. Every approved identifier assignment must be recorded in the ledger, including the identifier, artifact family, assigned object, assignment authority, assignment date, and current disposition. Ledger entries are immutable; identifiers must never be deleted, reassigned, or reused. The validator will use the ledger as the authoritative source for historical allocation and non-reuse validation.
- **Rationale:** A deliberate ledger provides durable assignment authority independent of repository-history completeness.
- **Implementation consequences:** Git history is not authoritative. Current-tree scanning still detects duplicate live IDs. Repository-validated identity claims are blocked until an approved baseline exists. The validator is read-only toward the ledger. Workstream 3 must define its schema, location, ownership, baseline procedure, change controls, and rules. Baseline candidates include at least `ARC-MET-001`, `ARC-REL-001`, `ARC-ADP-001`, and `AIS-CAREER-001`; this step does not populate them.
- **Risks:** An incomplete baseline blocks identity validation; unauthorized ledger edits could compromise allocation history.
- **Dependencies:** Ledger schema, location, owner, baseline approval, and immutable change-control procedure.
- **Blocks implementation:** It blocks repository-validated identity claims, but not structural engine development.
- **Validation implications:** Missing or unapproved baseline context yields `BLOCKING`; live duplicates yield `ERROR`.

### Decision 6 — Compatibility Configuration

- **Question:** How will temporary legacy acceptance be scoped and retired?
- **Options considered:** Permanent aliases; compatibility embedded in code; separate governed compatibility registry.
- **Approved choice:** Separate scoped compatibility registry.
- **Exact approved decision statement:** Compatibility behavior will be governed through a separate versioned registry. Each exception must define its legacy form, canonical treatment, applicable scope, rule identifier, severity, owner, effective period or exit criteria, and removal authority. Compatibility entries must not appear in permanent canonical registries. The validator will support a default current-compatibility mode and a strict mode that disables warning-only legacy acceptance.
- **Rationale:** Compatibility remains explicit, temporary, testable, and removable.
- **Implementation consequences:** Canonical registries contain no legacy aliases; modes consume the separate configuration.
- **Risks:** Unbounded exit criteria could make transitional behavior permanent.
- **Dependencies:** Approved compatibility entries and removal authority.
- **Blocks implementation:** Yes for compatibility behavior.
- **Validation implications:** Current mode warns only where approved; strict mode applies canonical failure behavior.

### Decision 7 — Warnings and Repository-Validated Readiness

- **Question:** When may warnings coexist with a `repository-validated` claim?
- **Options considered:** Never; all warnings; only explicitly approved warnings.
- **Approved choice:** Only explicitly approved warnings may coexist with `repository-validated`.
- **Exact approved decision statement:** `repository-validated` may coexist only with warnings explicitly approved for that readiness state. Every requested repository-aware validation layer must complete, and no `ERROR` or `BLOCKING` finding may exist. Each permitted warning must be governed through the rule or compatibility registry and recorded in the validation result. Unapproved warnings prevent a `repository-validated` claim even when the command exits successfully.
- **Rationale:** Transitional validity remains possible without overstating repository evidence.
- **Implementation consequences:** Warning records require readiness permission metadata and aggregate readiness evaluation.
- **Risks:** Exit code `0` could be misread as repository validation without inspecting readiness state.
- **Dependencies:** Rule and compatibility registries must identify permitted readiness warnings.
- **Blocks implementation:** Yes for readiness aggregation.
- **Validation implications:** Command success and readiness claims are separate output fields.

### Decision 8 — Report-Output Policy

- **Question:** When and where may validation reports be written?
- **Options considered:** Repository reports by default; automatic temporary reports; stdout with explicit output paths only.
- **Approved choice:** Stdout by default; explicit output path only.
- **Exact approved decision statement:** Validator output will be written to stdout by default. No report file will be created unless the caller explicitly requests one and provides an output path. The validator must not default to writing inside the repository. When a report is requested, the caller is responsible for selecting an ignored, temporary, or external destination.
- **Rationale:** Default validation remains non-mutating and automation-friendly.
- **Implementation consequences:** Console and JSON renderers target stdout; file output requires an explicit option and path.
- **Risks:** A caller may still select a tracked path; documentation and diagnostics must make that explicit.
- **Dependencies:** CLI and reporting contracts.
- **Blocks implementation:** No, but it blocks CLI release if absent.
- **Validation implications:** Non-mutation tests verify no report is created by default.

### Decision 9 — Existing PowerShell Script Disposition

- **Question:** How should existing validation and audit scripts be treated during migration?
- **Options considered:** Immediate deletion; indefinite parallel authority; time-bounded retention.
- **Approved choice:** Time-bounded compatibility retention.
- **Exact approved decision statement:** Existing PowerShell validation and audit scripts will be retained temporarily as legacy compatibility and migration utilities. They will not define canonical validation behavior. Their useful checks may be migrated into the Python validator, after which each script will be deprecated or retained only for a separately documented purpose. Removal requires pilot parity, replacement documentation, and Repository Owner approval.
- **Rationale:** Controlled retention reduces migration risk without creating permanent dual authority.
- **Implementation consequences:** Script-by-script parity and disposition evidence are required.
- **Risks:** Users may continue treating legacy output as canonical.
- **Dependencies:** Pilot parity, replacement documentation, and approval.
- **Blocks implementation:** No.
- **Validation implications:** Legacy scripts are not used to determine canonical validator results.

### Decision 10 — Validator Architecture Record

- **Question:** Is a separate validator ADR or architecture document required?
- **Options considered:** Architecture ADR; tool-local design record; Workstream records only.
- **Approved choice:** Workstream records only.
- **Exact approved decision statement:** Workstream 3 will not create a separate architecture-level or tool-local validator architecture record. The approved validator decisions, implementation boundaries, validation contracts, and migration rationale will be preserved through the Workstream 3 planning, decision, implementation, validation, and closeout records. Canonical architecture documents will be updated only where validator implementation reveals a direct contradiction or requires an approved governance change.
- **Rationale:** Workstream provenance is sufficient without inventing a new architecture object or authority.
- **Implementation consequences:** No validator ADR or architecture ID is created. Registries cite existing authorities directly.
- **Risks:** Workstream records must remain complete and mutually consistent.
- **Dependencies:** Controlled Workstream documentation and change review.
- **Blocks implementation:** No.
- **Validation implications:** No validator-specific architecture authority may supersede cited standards.

## 6. Consolidated Approved Contract

| Decision | Approved choice | Implementation consequence |
|---|---|---|
| 1 | Python core with thin PowerShell wrapper | Python alone owns executable rules and results |
| 2 | Versioned YAML projections | Registries cite and remain subordinate to canonical Markdown |
| 3 | Stable IDs, severities, and exit codes | Findings and process outcomes have durable contracts |
| 4 | Explicit family registry | Scope comes from governed matchers and exclusions |
| 5 | Append-only allocation ledger only | Ledger governs historical assignment; missing baseline blocks identity readiness |
| 6 | Separate compatibility registry | Legacy behavior is scoped, warning-based, and removable |
| 7 | Approved warnings only | Repository readiness requires completed layers and governed warnings |
| 8 | Stdout by default | Reports require an explicit caller-provided path |
| 9 | Time-bounded script retention | Existing scripts remain noncanonical until parity and approved disposition |
| 10 | Workstream records only | No ADR or new architecture ID is created |

## 7. Authority and Precedence

1. Canonical Markdown architecture and family standards remain normative.
2. The decision log governs Workstream 3 implementation choices only.
3. YAML registries are subordinate implementation projections.
4. Python is the sole executable rule-engine authority.
5. The PowerShell wrapper is pass-through only.
6. The allocation ledger is authoritative for historical assignment and non-reuse.
7. Validation does not mutate repository content.
8. Publication workflows remain separate.
9. Workstream records do not create competing architecture authority.

## 8. Explicit Non-Decisions and Deferred Items

This decision package does not:

- create an architecture ADR;
- assign a validator architecture ID;
- populate the ID allocation ledger;
- modernize templates;
- migrate legacy artifacts;
- remove compatibility support;
- delete old PowerShell scripts;
- modify publication tooling;
- create CI workflows; or
- stage, commit, push, or publish implementation.

## 9. Implementation Gates

1. **Before registry creation:** approve projection schemas, locations, authority citations, ownership, and drift behavior.
2. **Before ledger baseline approval:** approve ledger schema, location, owner, baseline inventory, assignment evidence, and immutable change control.
3. **Before executable-rule implementation:** approve runtime packaging, initial rule catalog, severities, exits, and family scope.
4. **Before compatibility severity changes:** complete impact analysis, update fixtures, document migration state, and receive Repository Owner approval.
5. **Before pilot interpretation:** freeze validator version, registry projections, fixtures, pilot boundary, and expected results.
6. **Before old-script deprecation:** demonstrate check parity, publish replacement instructions, identify retained unique purposes, and receive Repository Owner approval.
7. **Before final package staging and commit preparation:** pass automated tests, non-mutation checks, deterministic-output checks, pilot review, staged-boundary review, and Repository Owner approval.

## 10. Change Control

These decisions may not be silently changed during implementation. A change requires documented impact analysis and Repository Owner approval. Changed decisions must update both this log and the Workstream 3 implementation specification.

Released rule identifiers and retired rule numbers are never reused. Ledger allocations are immutable and never deleted, reassigned, or reused. Changes to normative authority require corresponding updates to the cited canonical standards before or with affected implementation projections.

## 11. Approval Record

- Repository Owner approval: Approved
- Approval date: 2026-08-05
- Implementation status: Not started
- Commit status: Not staged or committed
- Publication status: Not published

## 12. Revision History

| Version | Status | Date | Summary |
|---|---|---|---|
| `"1.0.0"` | `approved` | `2026-08-05` | Initial approved Workstream 3 validator-modernization governance decisions |
