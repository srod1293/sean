---
title: AI System Specification Standard
id:
object_type: standard
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/ai-systems/ai-system-specification-standard.md
relationships:
  references:
    - ARC-MET-001
    - ARC-REL-001
    - ARC-ADP-001
---

# AI System Specification Standard

## 1. Purpose

This standard defines the governed family contract for AI System Specifications. It provides consistent identity, metadata, routing, lifecycle, relationships, versioning, validation, and authority boundaries for platform-independent descriptions of managed AI systems.

## 2. Scope

This standard applies to managed AI System Specifications under `docs/ai-systems/`. Domain-specific specifications reside under `docs/ai-systems/<domain>/`.

Detailed validator code, template implementation, platform-specific configuration, and the content of individual system specifications are outside this standard's implementation scope.

## 3. Authority and Precedence

The Metadata Standard (`ARC-MET-001`) remains the sole universal metadata, permanent object-type, lifecycle, and identifier-governance authority. This family standard extends that universal contract and must not redefine it.

The Relationship Model (`ARC-REL-001`) governs repository relationship semantics. The Platform Adapter Model (`ARC-ADP-001`) governs platform-adapter architecture. If this document conflicts with any of those authorities, the applicable architecture authority takes precedence.

## 4. Family Definition

An AI System Specification is a platform-independent managed artifact that defines an AI system's authoritative behavior, responsibilities, controls, dependencies, limitations, and implementation contract. Its canonical `object_type` is `ai-system-specification`.

A specification describes the managed system independently of any one runtime, vendor, interface, wrapper, or deployment environment.

## 5. Canonical Routing and Filenames

AI System Specifications use this routing pattern:

```text
docs/ai-systems/<domain>/<system-name>-ai-system-specification-v<version>.md
```

The domain and system-name path components use lowercase hyphenated values. The filename version is a three-part semantic version matching the YAML `version` value without quotation marks.

The family index is `docs/ai-systems/README.md`. A domain index at `docs/ai-systems/<domain>/README.md` is required when canonical specifications are introduced for that domain.

### 5.1 Package Version Authority

A standardized package has exactly one canonical baseline. Its package directory and specification `domain` identify the logical system. Versions retain the same `system_name` and any assigned AIS ID. Lifecycle remains on each artifact. Authority belongs to the package index.

For backward compatibility, a package with exactly one specification and no `version_authority` declaration has that specification as its baseline. A package with multiple specifications must declare every version in the domain README's YAML front matter. The `version_authority` mapping uses quoted three-part version keys. Each entry has these fields:

- `authority` is `canonical` for exactly one version and `candidate` for each other version. Candidate specifications and companions must be in `review`.
- `specification` names the matching Markdown file in the package directory. Every specification must be referenced exactly once and receives independent validation.
- `knowledge` and `behavior` are repository-relative Markdown paths in the existing Knowledge and Behavioral directories. Each companion must match its role, package domain, version, and declared artifact path.
- `source` contains a repository-relative prompt `path` under `docs/ai-platforms/prompts/`. A working-tree prompt must exist and its filename must end in `-v<version>.md`. A canonical baseline can prescribe a historical prompt by additionally declaring a full Git commit `revision`. The Validator checks the pinned reference's form. Release review verifies the historical file at that revision.

The [Meeting Recap package index](meeting-recap/README.md) shows this declaration in use. The existing README front matter and artifact metadata provide one authority map per package without adding a separate registry.

## 6. Universal Core Metadata

Every managed AI System Specification begins with the universal core fields in the exact order governed by `ARC-MET-001`:

1. `title`
2. `id`
3. `object_type`
4. `status`

The object type must be `ai-system-specification`. Lifecycle status must use the universal registry in Section 12.

## 7. Required Family Metadata

After the universal core, every AI System Specification requires:

- `owner`: accountable person, role, team, or function;
- `version`: quoted three-part semantic version;
- `domain`: lowercase hyphenated domain name;
- `system_name`: stable human-readable managed-system name; and
- `canonical_path`: repository-relative canonical path.

Approved and published specifications must contain meaningful values for every universal and family-required field.

The internal package check permits the exact YAML string `id: ""` for an unresolved `draft` or `review` AI System Specification, including a review-stage canonical baseline. The same exception covers Knowledge and Behavioral companions explicitly declared by the package version authority map while those artifacts remain in `draft` or `review`. YAML null, whitespace-only values, and blank approved or published IDs are invalid. This exception applies to package validation. General single-artifact identifier validation and publication requirements still apply. Package validation does not allocate IDs or determine publication readiness.

## 8. Optional Family Metadata

The following fields are permitted only when meaningful and source-supported:

- `description`
- `implementation_status`
- `deployment_stage`
- `target_platforms`
- `platform_adapters`
- `knowledge_dependencies`
- `behavior_dependencies`
- `supersedes`
- `superseded_by`
- `related_systems`
- `last_updated`
- `tags`

Omit unsupported optional fields. Lists such as target platforms, dependencies, related systems, and tags are not globally fixed value registries unless a later governed extension explicitly establishes one.

## 9. Controlled Optional Values

Operational metadata supplements repository lifecycle; it never replaces or changes lifecycle status.

### 9.1 implementation_status

`implementation_status` measures implementation completeness or availability. Permitted values are:

| Value | Meaning |
|---|---|
| `not-implemented` | No implementation of the specified system exists. |
| `partially-implemented` | Some required responsibilities or capabilities exist, but implementation is incomplete. |
| `implemented` | All required specified behavior is implemented, independent of deployment. |
| `suspended` | An implementation exists but has intentionally been made temporarily inactive. |
| `retired` | The implementation has been permanently withdrawn. |

`retired` does not mean lifecycle `archived`, and `suspended` does not alter the specification lifecycle.

### 9.2 deployment_stage

`deployment_stage` measures operational rollout. Permitted values are:

| Value | Meaning |
|---|---|
| `conceptual` | The system exists as a design or specification without an active implementation. |
| `development` | Implementation is under active construction. |
| `testing` | Implementation is undergoing verification. |
| `pilot` | The system is in limited, controlled operational use. |
| `production` | The system is approved for routine operational use. |

`implementation_status` and `deployment_stage` are orthogonal. Neither field may be inferred solely from the other.

## 10. AIS Namespace and Domain-Token Governance

This standard formally approves the namespace syntax `AIS-<DOMAIN>-<NUMBER>` for AI System Specifications.

Rules:

- identifiers are uppercase and hyphenated;
- `DOMAIN` must be an approved uppercase domain token;
- `NUMBER` is a zero-padded three-digit number;
- every assignment requires repository uniqueness validation;
- identifiers are never reused;
- the same managed AI system retains its ID across versions; and
- distinct managed systems receive distinct IDs.

This standard formally approves `CAREER` as the domain token for `career-development`. Approval of a token does not assign an identifier.

The Repository Owner, or delegated Repository Architecture authority, must approve an ID assignment after namespace, token, syntax, and repository uniqueness validation succeeds.

## 11. ID Assignment and Retention

An AIS ID may be assigned only when:

1. the specification represents a distinct managed AI system;
2. its domain token is approved;
3. its number is available;
4. repository-wide uniqueness validation succeeds;
5. required metadata and canonical routing are resolved; and
6. the Repository Owner or delegated Repository Architecture authority approves assignment.

An ID remains stable when the specification changes title, owner, status, path, platform support, or version. Major revisions retain the ID when the same managed system continues. A replacement that represents a distinct managed system receives a distinct ID.

## 12. Universal Lifecycle

AI System Specifications use only the universal lifecycle values governed by `ARC-MET-001`:

- `draft`
- `review`
- `approved`
- `published`
- `archived`

Operational maturity, implementation completeness, deployment stage, validation outcome, and desired readiness must not be encoded in `status`.

## 13. Relationship Fields and Semantics

AI System Specifications normally use the approved flat fields below. Values are stable managed-artifact IDs, never filenames or paths. Omit unresolved relationships rather than inventing IDs, and do not duplicate the same relationship through nested and flat representations.

### 13.1 knowledge_dependencies

Identifies managed knowledge artifacts whose durable domain knowledge is required by the specified system. Direction is from the specification to the knowledge artifact.

### 13.2 behavior_dependencies

Identifies managed behavior artifacts providing reusable tasks, roles, or workflows required by the specified system. Direction is from the specification to the behavior artifact.

### 13.3 platform_adapters

Identifies managed platform adapters that implement the specification for particular platforms. Direction is from the specification to the adapter. An adapter implements but does not replace the specification.

### 13.4 related_systems

Identifies other managed AI System Specifications with a meaningful system-level association that is not dependency or replacement. Direction is from the declaring specification to the related system; reciprocal declarations are optional when useful.

### 13.5 supersedes and superseded_by

`supersedes` points from a replacement specification to the specification it replaces. `superseded_by` points from the replaced specification to its replacement. Their semantics remain governed by `ARC-REL-001`.

## 14. Versioning and Change Classification

Versions use quoted three-part semantic versioning:

```yaml
version: "MAJOR.MINOR.PATCH"
```

- Increment `PATCH` for corrections or clarifications without required behavioral change.
- Increment `MINOR` for backward-compatible capabilities, workflows, or supported use cases.
- Increment `MAJOR` for breaking behavior, removed responsibilities, changed approval controls, changed interfaces, or incompatible metadata requirements.

The same managed AI system retains the same AIS ID across versions.

## 15. Knowledge, Behavior, and Adapter Authority Boundaries

- AI System Specifications define authoritative system behavior and responsibilities.
- Knowledge files provide durable domain knowledge but may not redefine system governance.
- Behavior files provide reusable task, role, or workflow behavior but may not override an AI System Specification.
- Platform adapters implement specifications for particular platforms but may not weaken approval, safety, repository, privacy, or validation controls.

Implementation artifacts must resolve ambiguity by following the specification and applicable architecture authorities, not by silently changing governed behavior.

## 16. Draft and Incomplete-Value Policy

A blank `id:` is permitted only in an approved noncanonical draft before repository validation and assignment. Unresolved required family metadata is permitted only in a clearly identified noncanonical draft.

`docs/ai-systems/ai-system-specification-standard.md` is itself a noncanonical draft during Workstream 2. Its blank `id:` is temporarily permitted under this draft exception and must be resolved before the standard becomes canonical, approved, or published.

Unsupported optional fields must be omitted. `unknown` is not broadly permitted. Provisional classifications, paths, namespaces, or proposed identifiers belong in explanatory prose rather than final YAML.

Approved or published specifications require all mandatory metadata. Placeholders may exist in governed templates, but generated specifications must remove them.

## 17. Five-Layer Validation Model

Passing one layer does not imply success at a later layer.

### 17.1 Structural Validation

Confirms line-one YAML delimiters, parseable YAML, unique keys, core field order, field syntax, list structure, dates, headings, and quoted three-part version syntax.

### 17.2 Registry Validation

Confirms canonical object type, universal lifecycle, controlled operational values, approved relationship field names, and approved namespace and domain token.

### 17.3 Repository Validation

Confirms ID uniqueness and non-reuse, canonical routing and path, duplicate status, relationship target existence, and stable-ID references.

### 17.4 Family Validation

Confirms required family metadata, AIS syntax, domain and filename consistency, supported optional fields, relationship target families, authority boundaries, and family versioning rules.

### 17.5 Publication Validation

Confirms complete mandatory metadata, repository validation, approval evidence, publication eligibility, resolved controls and limitations, final navigation, and authorized publication action.

## 18. Publication Requirements

Before publication, a specification must:

1. use complete canonical metadata;
2. have an approved, repository-unique AIS ID;
3. pass all five validation layers;
4. use an eligible universal lifecycle state;
5. resolve required relationships and navigation;
6. contain no placeholders or unsupported values;
7. preserve documented approval, safety, privacy, repository, and validation controls; and
8. receive publication authorization.

Approval does not itself perform publication.

## 19. Templates and Generated Specifications

Governed templates may provide clearly marked placeholders for required values. A generated specification must replace mandatory placeholders, remove unused optional fields, and pass the applicable validation layers.

Template files and validator implementations are delivered through their dedicated workstreams and do not gain authority over this standard.

## 20. Migration and Pilot Adoption

Existing AI-system drafts migrate through deliberate review. Migration must preserve useful system behavior, responsibilities, controls, limitations, and provenance while aligning metadata, routing, relationships, and authority references.

The current Career Development AI System Specification draft is the first intended pilot. It remains noncanonical until its alignment package is approved. This statement does not assign a pilot ID or authorize publication.

## 21. Examples

Examples demonstrate structure and do not assign real repository identifiers.

### 21.1 Noncanonical Draft

```yaml
---
title: Example AI System Specification
id:
object_type: ai-system-specification
status: draft
owner: Repository Architecture
version: "0.1.0"
domain: example
system_name: Example AI System
canonical_path: docs/ai-systems/example/example-ai-system-specification-v0.1.0.md
---
```

The blank ID is permitted only while this is an approved noncanonical draft.

### 21.2 Repository-Validated Specification

```yaml
---
title: Example AI System Specification
id: AIS-EXAMPLE-001
object_type: ai-system-specification
status: review
owner: Repository Architecture
version: "1.0.0"
domain: example
system_name: Example AI System
canonical_path: docs/ai-systems/example/example-ai-system-specification-v1.0.0.md
---
```

This illustrative ID is valid only if `EXAMPLE` has been approved and repository validation confirms assignment authority and uniqueness.

### 21.3 Optional Operational Metadata

```yaml
implementation_status: partially-implemented
deployment_stage: testing
target_platforms:
  - example-platform
```

These values describe implementation and rollout, not document lifecycle.

### 21.4 Stable-ID Relationships

```yaml
knowledge_dependencies:
  - KNW-EXAMPLE-001
behavior_dependencies:
  - BHV-EXAMPLE-001
platform_adapters:
  - ADP-EXAMPLE-001
related_systems:
  - AIS-OTHER-001
```

Illustrative relationships may be used only when every target is a real, governed, stable ID.

## 22. Governance and Change Control

Changes to universal metadata, permanent object types, lifecycle, or repository-wide identifier governance require revision of `ARC-MET-001`. Changes to repository relationship semantics require revision of `ARC-REL-001`. Changes to platform-adapter architecture require revision of `ARC-ADP-001`.

Family-level changes must identify schema, routing, validation, migration, compatibility, tooling, template, navigation, and recovery effects. Repository Owner or delegated Repository Architecture approval is required before assigning IDs under newly registered domain tokens.

## 23. Revision History

| Version | Status | Summary |
|---|---|---|
| `"1.0.0"` | `draft` | Initial AI System Specification family standard |
