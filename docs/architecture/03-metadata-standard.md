---
title: Metadata Standard
id: ARC-MET-001
object_type: standard
status: draft
owner: Repository Architecture
version: "2.1.0"
canonical_path: docs/architecture/03-metadata-standard.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
---

# Metadata Standard

## 1. Purpose

The Metadata Standard defines the canonical metadata contract for repository-managed artifacts. It provides consistent identity, classification, lifecycle, retrieval, validation, and governance while keeping required metadata proportionate to an artifact's role.

The standard supports human understanding, repository navigation, stable cross-references, AI retrieval, controlled automation, and progressive governance. It is platform-independent and does not prescribe tool-specific implementation procedures.

## 2. Scope

This standard applies only to explicitly governed artifact families. It does not automatically apply to every Markdown file in the repository.

Initially managed families may include:

- repository and architecture standards;
- AI System Specifications;
- knowledge files;
- behavior specifications;
- learning records;
- applied-learning records;
- source notes;
- governed templates; and
- managed indexes.

An artifact-family standard may define additional requirements within its approved scope. Supporting documentation remains outside this contract unless deliberately promoted into a managed family.

## 3. Canonical Authority

This file, `docs/architecture/03-metadata-standard.md`, identified by `ARC-MET-001`, is the sole canonical repository metadata authority.

Artifact-family standards, validators, templates, migration guides, platform adapters, and other implementation artifacts may implement or extend approved behavior. They must not redefine the universal core, permanent controlled values, identifier governance, readiness terminology, or authority of this standard.

Drafts, planning documents, exports, and migration inputs do not become metadata authorities merely because they contain complete or newer-looking guidance. A revision of this standard retains the identity `ARC-MET-001`; it does not create a second canonical metadata object.

## 4. Managed Artifacts and Supporting Documentation

A managed artifact is a durable repository object that belongs to an explicitly registered artifact family and is governed for identity, classification, lifecycle, retrieval, and maintenance.

Supporting documentation may include navigation notes, temporary working material, generated analysis, redirects, simple READMEs, and tool documentation. Supporting Markdown may remain lightweight and is not required to use managed-artifact metadata unless it is deliberately promoted.

The presence of front matter alone does not establish that a file is managed. Its governing family, role, and repository authority determine its classification.

## 5. Design Principles

### 5.1 Minimal Required Metadata

Require only metadata necessary for stable identity, classification, lifecycle, and the approved needs of an artifact family.

### 5.2 Human-Readable Values

Metadata must remain understandable without specialized tools.

### 5.3 Stable Identity

An approved identifier remains stable when a title, owner, status, version, or path changes.

### 5.4 Progressive Adoption

Existing artifacts migrate through controlled waves or when materially revised. Compatibility is temporary implementation behavior, not permanent schema ambiguity.

### 5.5 Governed Extensibility

Artifact families may add fields only through an approved extension with defined scope, meaning, validation, and compatibility behavior.

### 5.6 Meaningful Values

Optional metadata must be meaningful and supported. Do not add empty keys merely to complete a template.

### 5.7 One Canonical Classification

Each classification has one permanent canonical `object_type`. Legacy aliases may be read temporarily during migration but do not belong in the permanent registry.

## 6. YAML Front Matter

Managed artifacts store metadata as YAML front matter. The opening delimiter must be the first line of the file.

Rules:

- use `---` to open and close the block;
- place no content before the opening delimiter;
- use spaces rather than tabs;
- use lowercase `snake_case` field names;
- use lowercase, hyphenated controlled values unless a registry states otherwise;
- use ISO dates in `YYYY-MM-DD` form;
- use standard YAML block lists for multiple values;
- do not define the same key more than once; and
- preserve valid YAML syntax.

Nested YAML is permitted for the approved nested relationship model. Approved flat relationship fields are also permitted under Section 12. Flat-only YAML is not a repository requirement.

## 7. Universal Core Metadata

Every managed artifact requires four universal core fields.

### 7.1 `title`

`title` is the human-readable artifact name. It should use plain language, align with the primary heading when practical, and omit IDs and repository paths.

### 7.2 `id`

`id` is the stable repository identity. It must be unique, approved, and nonblank in canonical or published artifacts. A blank value is allowed only in an approved noncanonical draft while assignment remains unresolved.

### 7.3 `object_type`

`object_type` classifies the artifact using the permanent registry in Section 13. New artifacts may use canonical values only.

### 7.4 `status`

`status` communicates repository lifecycle and authority using exactly one universal value from Section 15. Domain evidence, completion, application, review activity, routing, and validation outcomes are not lifecycle states.

## 8. Canonical Core Field Order

The universal core fields must appear first and in this exact order:

1. `title`
2. `id`
3. `object_type`
4. `status`

New and materially revised managed artifacts use this order. Artifact-family fields and supplemental metadata follow the universal core.

## 9. Compatibility Period

During the controlled compatibility period:

- the target core order is required for new and materially revised artifacts;
- the legacy order `id`, `object_type`, `title`, `status` remains readable;
- validators warn rather than fail solely because a legacy artifact uses the legacy order;
- architecture artifacts migrate in a coordinated wave;
- readable legacy object types, statuses, and two-part versions produce migration warnings; and
- compatibility behavior must not be represented as a permanent canonical alias or value.

Missing required keys, duplicate keys, malformed YAML, unapproved new controlled values, and unresolved mandatory metadata in published artifacts remain failures when the applicable validation layer is active.

Compatibility for a rule may end only after:

1. this canonical standard is approved;
2. applicable artifact-family standards are approved;
3. validators support the target rule;
4. governed templates produce compliant artifacts;
5. a representative pilot succeeds;
6. the affected migration wave is complete;
7. indexes and relationships are consistent;
8. no unresolved blocking legacy values remain;
9. the Repository Owner approves removal of warning-only behavior; and
10. rollback or recovery evidence exists.

## 10. Artifact-Family Extensions

An artifact-family standard may require fields beyond the universal core when they serve a documented identity, retrieval, governance, or operational purpose. Family requirements must use approved names and values, define validation behavior, and remain consistent with this standard.

Detailed schemas for source notes, learning records, applied-learning records, knowledge files, behavior specifications, templates, indexes, and AI System Specifications belong in their approved artifact-family standards.

### 10.1 Architecture-Family Requirements

Architecture documents require these fields after the universal core:

- `owner`
- `version`
- `canonical_path`

These are architecture-family requirements, not universal core fields. Architecture documents may also use approved relationship metadata.

## 11. Supplemental Metadata

Supplemental metadata is optional unless an approved artifact-family standard makes it required. Include it only when meaningful and supported.

### 11.1 `owner`

Identifies the person, role, team, or function accountable for maintenance. Ownership must remain understandable and transferable.

### 11.2 `version`

Identifies the governed artifact version. Standards-first families use the quoted three-part format defined in Section 17.

### 11.3 `canonical_path`

Identifies the expected repository location. Use a repository-relative path with forward slashes and no drive letter, user directory, leading slash, or remote URL.

### 11.4 `created` and `last_updated`

Record meaningful lifecycle dates in `YYYY-MM-DD` format. Update `last_updated` for material revisions rather than incidental formatting changes.

### 11.5 `description`

Provides concise retrieval context when the title alone is insufficient.

### 11.6 `domain`

Identifies broad, stable subject areas using a YAML list. Do not use it for temporary initiatives or highly specific keywords.

### 11.7 `tags`

Provides optional discovery terms using lowercase, hyphenated values in a YAML list. Tags supplement rather than replace clear titles, types, domains, and relationships.

## 12. Relationship Metadata

Relationship metadata records meaningful, directional connections between managed artifacts. Targets use stable IDs and relationship names use the vocabulary governed by the Relationship Model.

### 12.1 Nested Relationship Model

Existing architecture documents may retain nested relationships:

```yaml
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
```

Nested relationship values must be YAML lists. Omit empty relationship types and do not duplicate a target under the same type.

### 12.2 Approved Flat Relationship Fields

An approved artifact family may use flat relationship fields:

```yaml
references:
  - SRC-001
supports:
  - LRN-001
```

Flat relationship fields require approval through the artifact-family standard. Their names and meanings must match the Relationship Model.

### 12.3 Transitional Dual-Model Rules

Validators support nested and approved flat representations during migration. An artifact must not express the same relationship in both forms. Existing nested relationships must not be converted automatically merely to achieve flatness.

The Relationship Model governs relationship vocabulary, direction, and meaning. This standard governs how approved relationship metadata participates in the repository metadata contract.

## 13. Canonical Object-Type Registry

The permanent registry contains one value per classification:

| Canonical value | Classification |
|---|---|
| `architecture` | Foundational architecture or design decision that is not itself a normative standard |
| `standard` | Required conventions, rules, or governed behavior |
| `framework` | Reusable organization of concepts or capabilities |
| `guide` | Explanatory or procedural guidance |
| `template` | Governed reusable starting artifact |
| `prompt` | Reusable AI prompt or instruction set |
| `source-note` | Source-derived evidence or reference notes |
| `learning-record` | Record of a learning event or lesson |
| `applied-learning-record` | Record of confirmed application of learning |
| `reference` | Durable reference material |
| `index` | Managed navigation and discovery artifact |
| `ai-system-specification` | A platform-independent specification defining an AI system's authoritative behavior, responsibilities, controls, dependencies, limitations, and implementation contract |

An artifact's subject, department, platform, or directory does not justify a new object type. New canonical values require governed extension under Section 22.

## 14. Object-Type Migration

Temporary compatibility handling recognizes these legacy mappings:

| Legacy value | Canonical replacement |
|---|---|
| `architecture-standard` | `standard` |
| `architecture-index` | `index` |
| `knowledge-file` | `reference` |

Legacy values remain readable during their approved migration waves and produce warnings. They are not permanent registry entries and must not be used by new artifacts.

AI System Specifications use the canonical `ai-system-specification` object type. The AI System Specification family standard governs AIS namespace syntax, domain-token registration, family metadata, routing, family validation, and ID-assignment prerequisites. This standard remains the universal metadata, permanent object-type, lifecycle, and identifier-governance authority.

## 15. Universal Lifecycle

The permanent lifecycle registry contains exactly:

| Status | Meaning |
|---|---|
| `draft` | Content is being developed and may contain unresolved work |
| `review` | Content is structurally ready for deliberate evaluation |
| `approved` | Content has been accepted as authoritative |
| `published` | Approved content is active and available for routine intended use |
| `archived` | Content is retained but no longer active guidance |

Lifecycle values use lowercase. Status must describe actual governance state rather than desired appearance.

## 16. Domain Status Migration

The following current values do not map automatically to the universal lifecycle:

- `needs-review`
- `completed`
- `applied`
- `reviewed`
- `relocated`
- `split`
- `validated`

For each affected artifact, determine lifecycle from its actual governance state. Domain meaning may later require separately approved non-lifecycle metadata in an artifact-family standard. This standard does not invent those fields.

During compatibility, recognized legacy values produce migration warnings rather than false automatic mappings. A legacy value becomes a failure only after its family has approved preservation rules, completed its migration wave, and exited compatibility.

## 17. Semantic Versioning

Repository standards, architecture documents, AI System Specifications, validators, and governed templates use quoted three-part semantic versions when new or materially revised:

```yaml
version: "2.0.0"
```

Readable legacy two-part versions remain temporarily valid with warnings. Other managed families migrate to semantic versioning when materially revised or when their family standard requires it.

### 17.1 Patch Changes

Increment `PATCH` for corrections, formatting, and documentation clarification that do not change required behavior.

### 17.2 Minor Changes

Increment `MINOR` for backward-compatible enhancements, optional capabilities, and additions that preserve existing compliant behavior.

### 17.3 Major Changes

Increment `MAJOR` for breaking structural, schema, lifecycle, controlled-value, or behavioral changes that require migration.

## 18. Identifier and Namespace Governance

Identifiers must be unique, stable, nonreused, and assigned from an approved namespace. They remain unchanged when an artifact moves, changes title, changes owner, changes status, or receives a new version.

Before assignment, repository-aware validation must confirm namespace authority, syntax, uniqueness, and compatibility with the artifact family. A partial repository listing or existing prefix does not authorize a new namespace or next value.

Identifiers should not encode mutable facts such as path, owner, lifecycle status, publication date, or version. New namespaces require approval through extension governance.

## 19. Incomplete, Unknown, and Provisional Values

### 19.1 Required Fields

Required keys and values must be present in canonical and published managed artifacts. Blank required values are allowed only in approved noncanonical drafts and must be resolved before canonical validation or publication unless an explicit exception is approved.

### 19.2 Optional Fields

Omit unsupported optional fields. Do not preserve empty optional keys merely to complete a template.

During compatibility, existing blank optional fields produce warnings. They should be removed or populated when the artifact is materially revised.

### 19.3 Approved `unknown` Values

`unknown` is permitted only for fields explicitly approved by the applicable artifact-family standard. It must not substitute for required repository identity, classification, lifecycle, or authority metadata.

Existing unapproved uses produce compatibility warnings and require family-aware review rather than silent deletion or invention.

### 19.4 Template Placeholders

Governed templates may contain clearly marked placeholders. Placeholder syntax and permitted fields are defined by the applicable template standard.

Generated artifacts must remove unused placeholders. Published artifacts may not contain unresolved mandatory placeholders without an approved exception.

## 20. Repository Readiness Terminology

Readiness terms describe workflow evidence. They are not lifecycle statuses and are not mandatory YAML fields.

### 20.1 `repository-compatible`

Structurally aligned with the applicable repository contract and suitable for repository review. Compatibility does not confirm identifier uniqueness, routing, duplicates, relationships, or publication authority.

### 20.2 `repository-validated`

Confirmed through repository-aware checks for identifiers, routing, controlled values, duplicate status, and applicable relationships. The term may be used only when those checks actually ran and succeeded.

## 21. Validation Layers

Validation is layered:

1. **Syntax validation** confirms line-one delimiters, parseable YAML, key uniqueness, spacing, names, lists, dates, and version syntax.
2. **Core-contract validation** confirms required core fields, target or temporarily compatible order, required values, and controlled values.
3. **Repository-aware validation** confirms ID uniqueness and namespace approval, routing, duplicates, canonical paths, and relationship targets.
4. **Artifact-family validation** confirms family requirements, extensions, domain rules, and placeholders.
5. **Publication validation** confirms lifecycle readiness, approval, final content, and applicable publication controls.

Passing an earlier layer does not imply success at a later layer. Validators must distinguish warnings from failures and identify the compatibility rule responsible for a warning.

## 22. Extension Governance

An extension may add an artifact family, supplemental field, controlled value, relationship representation, or validation rule when it:

- addresses a documented need not represented by an existing rule;
- defines scope, meaning, syntax, ownership, and validation;
- avoids overlapping or synonymous fields;
- remains compatible with the universal core and lifecycle;
- identifies migration and backward-compatibility effects; and
- receives approval from the responsible repository authority.

Artifact-family extensions may narrow permitted behavior but must not redefine repository-wide governance. Permanent additions to canonical registries require revision of this standard.

## 23. Change Control

Metadata changes are classified as:

- **Editorial**: wording, examples, formatting, or clarification with no behavior change.
- **Additive**: optional capability or approved value that does not invalidate compliant artifacts.
- **Behavioral**: expected generation, validation, routing, interpretation, or lifecycle behavior changes while compatibility may remain possible.
- **Breaking**: current canonical rules, compliant artifacts, validators, templates, IDs, paths, or required metadata become invalid without migration.

Editorial corrections normally require a patch version. Backward-compatible additions require a minor version. Breaking structural, schema, lifecycle, or behavioral changes require a major version and explicit architecture review.

A change proposal must identify affected families, validators, templates, relationships, indexes, migration needs, compatibility behavior, and recovery points before approval.

## 24. Backward Compatibility and Migration

Migration occurs in controlled waves. Update metadata when:

- creating a new managed artifact;
- materially revising an existing managed artifact;
- migrating an approved artifact family;
- promoting supporting documentation into a managed family;
- resolving an identity, retrieval, maintenance, or governance problem; or
- executing the coordinated architecture migration.

Do not require immediate conversion of supporting Markdown or unrelated historical files. Preserve useful meaning, stable identity, history, and relationships. Do not silently change lifecycle or domain meaning.

Temporary compatibility readers may recognize legacy order, relationship representation, object types, statuses, and versions. Writers must produce the target contract. Compatibility warnings and their exit gates must be documented and recoverable.

## 25. Examples

### 25.1 Minimal Managed Artifact

```yaml
---
title: Repository Contribution Guide
id: GDE-001
object_type: guide
status: draft
---
```

### 25.2 Architecture Standard

```yaml
---
title: Metadata Standard
id: ARC-MET-001
object_type: standard
status: draft
owner: Repository Architecture
version: "2.0.0"
canonical_path: docs/architecture/03-metadata-standard.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
---
```

### 25.3 Transitional Nested Relationships

```yaml
relationships:
  references:
    - ARC-MET-001
  supports:
    - ARC-RET-001
```

This approved nested representation remains valid for architecture documents during migration.

### 25.4 Approved Flat Relationships

```yaml
references:
  - SRC-001
supports:
  - LRN-001
```

This representation is valid only when approved by the artifact-family standard. Do not duplicate these relationships under a nested `relationships` key in the same artifact.

### 25.5 Noncanonical Draft with Unresolved ID

```yaml
---
title: Proposed System Specification
id:
object_type: standard
status: draft
version: "1.0.0"
---
```

The blank required ID is allowed only while the artifact is an approved noncanonical draft. This example does not establish the final classification or namespace for AI System Specifications.

### 25.6 Supporting Markdown

```markdown
# Training

This directory contains training records.
```

Supporting Markdown does not require managed-artifact metadata unless deliberately promoted into a governed family.

## 26. Glossary

**Artifact-family extension**: Approved requirements that apply to a defined managed family in addition to the universal core.

**Canonical value**: The single permanent controlled value approved for a classification or lifecycle meaning.

**Compatibility period**: A time-bounded migration interval in which approved legacy forms remain readable and produce warnings.

**Managed artifact**: A durable object in an explicitly governed artifact family.

**Noncanonical draft**: Working content that has not become repository authority and may contain explicitly permitted unresolved required values.

**Repository-compatible**: Structurally aligned and suitable for repository review.

**Repository-validated**: Confirmed through repository-aware checks for identifiers, routing, controlled values, duplicates, and applicable relationships.

**Supporting documentation**: Repository Markdown outside an explicitly managed family unless deliberately promoted.

## 27. Revision History

| Version | Status | Summary |
|---|---|---|
| `"1.0"` | `draft` | Initial metadata standard defining managed Knowledge Object metadata. |
| `"2.0.0"` | `draft` | Coordinated major revision establishing canonical core order, governed families, dual relationship compatibility, permanent registries, universal lifecycle, standards-first semantic versioning, layered validation, and controlled migration. |
| `"2.1.0"` | `draft` | Additive registration of the AI System Specification family, its canonical object type, and its governed family-extension responsibilities. |

## 28. Canonical Authority Summary

`ARC-MET-001` at `docs/architecture/03-metadata-standard.md` is the sole canonical repository metadata authority. The universal core order is `title`, `id`, `object_type`, `status`. Approved artifact-family standards may extend this contract but may not redefine it.

Legacy formats remain readable only through temporary, governed compatibility behavior. New and materially revised managed artifacts use canonical values and target structure. No draft, migration input, validator, template, adapter, or supporting document creates a second metadata authority.
