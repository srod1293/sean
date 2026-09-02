---
title: Repository Metadata Standard
id:
object_type: standard
status: needs-review
version: "1.0.0"
---

# Repository Metadata Standard

## 1. Purpose

This standard defines the canonical metadata contract for repository-managed Markdown artifacts. It provides a consistent basis for identity, classification, lifecycle management, retrieval, validation, and governance without tying the repository to a particular platform or tool.

## 2. Scope

This standard applies repository-wide to Markdown artifacts managed as durable knowledge objects. Lightweight navigation files, temporary notes, generated output, and other supporting files may use reduced or no front matter unless another governing standard promotes them to managed artifacts.

Adoption may be progressive. Existing artifacts are not invalid solely because they predate this standard, but materially revised or newly governed artifacts should converge on it.

## 3. Authority

This document is the centralized canonical authority for repository metadata governance. Lower-level tools, templates, adapters, content-family specifications, and validation procedures may implement this contract or extend approved behavior. They must not redefine its core fields, field order, controlled-value governance, identifier rules, or readiness terminology.

When another repository document conflicts with this standard on shared metadata governance, this standard controls after it is reviewed and approved through repository governance. Until then, it is a repository-compatible draft with `needs-review` status.

## 4. Repository Design Principles

Repository metadata must follow these principles:

1. **Minimal core**: require only the metadata necessary for stable identity, classification, and lifecycle control.
2. **Human readability**: values must remain understandable without specialized software.
3. **Stable identity**: an approved identifier remains stable when a title or path changes.
4. **Flat structure**: front matter must not use nested mappings.
5. **Meaningful extension**: supplemental fields exist only for a supported retrieval, governance, or operational purpose.
6. **No invented evidence**: metadata must be supported by repository state or source material.
7. **No empty optional fields**: omit unsupported optional keys rather than retaining blanks from a template.
8. **Progressive compatibility**: older artifacts may be migrated when materially revised.
9. **Separation of concerns**: shared governance belongs here; content-family behavior belongs in its governing specification.

## 5. Flat YAML Front Matter

Front matter must begin on line 1 and be delimited by `---`. No content may precede the opening delimiter. The mapping must be flat: every field is a top-level scalar or a standard YAML list, and nested mappings are prohibited.

Formatting requirements are:

- lowercase `snake_case` field names;
- spaces rather than tabs;
- ISO dates in `YYYY-MM-DD` format;
- standard YAML block lists when multiple values are needed;
- lowercase, hyphenated controlled values unless a registry states otherwise;
- no duplicate keys;
- valid YAML syntax; and
- quoted semantic versions in `"MAJOR.MINOR.PATCH"` form.

## 6. Required Repository Core Fields

Every repository-managed Markdown artifact requires these four core fields:

| Field | Requirement |
|---|---|
| `title` | Human-readable artifact name, aligned with the primary heading when practical. |
| `id` | Stable repository identifier; blank only while assignment is unresolved and the artifact remains a draft. |
| `object_type` | Approved classification from the object type registry. |
| `status` | Approved lifecycle value for the applicable repository domain. |

An unresolved blank `id:` is permitted only for a repository-compatible draft awaiting repository-aware identifier validation. It is not valid for a repository-validated or published artifact.

## 7. Canonical Core Field Order

The core fields must appear first and in this exact order:

1. `title`
2. `id`
3. `object_type`
4. `status`

Supplemental fields follow the four core fields. For a versioned artifact, `version` should be the first supplemental field.

## 8. Supplemental Metadata

Supplemental metadata may be added only when meaningful, source-supported, and permitted by a repository or content-family standard. Common examples include:

- `version` for versioned standards, templates, prompts, or operational specifications;
- `owner` for accountable maintenance ownership;
- `created` and `last_updated` for material lifecycle dates;
- `canonical_path` for an authoritative repository-relative location;
- `description` when the title is insufficient for retrieval;
- `domain`, `tags`, or `skills` as standard YAML lists; and
- flat relationship fields such as `references`, `depends_on`, `extends`, `governs`, or `supports`, expressed as lists of validated IDs.

Do not preserve a blank optional field merely to complete a template. The blank `id:` exception exists only because the core field is required while repository-aware assignment is pending.

## 9. Controlled Values

Controlled values are governed registries, not free-form labels. A value may be used only when it is:

- listed in this standard;
- listed in an approved domain extension; or
- retained temporarily under a documented backward-compatibility rule.

Topic, department, platform, or directory names should be represented through the document body, routing, or an approved supplemental field rather than invented object types or statuses.

## 10. Object Type Registry

Approved object types currently are:

- `standard`
- `framework`
- `guide`
- `template`
- `prompt`
- `reference`
- `source-note`
- `learning-record`
- `applied-learning-record`
- `index`

New object types require governance review, a clear definition, a demonstrated gap in the registry, and a compatibility assessment.

## 11. Career Development Status Registry

Approved statuses for Career Development artifacts are:

| Status | Meaning |
|---|---|
| `draft` | Content is being developed and is not ready for review. |
| `needs-review` | Content is structurally prepared but requires review or repository validation. |
| `completed` | The supported learning or certification record is complete. |
| `applied` | Supported evidence confirms that learning was used in practice. |
| `archived` | The artifact is retained for history but is no longer active. |

Other repository domains may define approved status registries through governed extensions. They must not silently change the meanings above.

## 12. ID and Namespace Rules

Identifiers must be unique, stable, repository-approved, and assigned from an approved namespace. They must not encode mutable information such as status, owner, path, title, or publication date.

Before assignment, repository-aware validation must check existing IDs, namespace policy, and the next approved value. Authors and automated systems must not invent a namespace or infer the next identifier from a partial listing. In particular, the existence of one prefix does not authorize a new prefix.

An assigned ID:

- must not be reused;
- must remain unchanged after moves or title changes;
- must use the syntax defined by its approved namespace;
- must be checked for exact and case-insensitive duplication; and
- must resolve to only one active managed artifact.

## 13. Semantic Versioning

Versions must use quoted semantic versioning:

```yaml
version: "1.0.0"
```

Increment rules are:

- **Patch**: corrections, formatting, and documentation clarification.
- **Minor**: backward-compatible enhancements.
- **Major**: breaking structural, schema, or behavioral changes.

Draft iteration does not require a version change for every edit, but a version must accurately describe the artifact presented for approval or publication.

## 14. Repository Readiness Terminology

`repository-compatible` means structurally aligned and suitable for repository review.

`repository-validated` means repository-aware checks have confirmed identifiers, routing, controlled values, duplicate status, and applicable relationships.

These are workflow terms, not lifecycle statuses, and they are not mandatory YAML fields. A compatible draft must not be described as validated unless the required checks actually ran and succeeded.

## 15. Validation Layers

Validation is layered:

1. **Syntax validation** confirms delimiters, YAML parsing, flat structure, spacing, field names, dates, lists, and quoted semantic versions.
2. **Core-contract validation** confirms required fields, canonical order, nonempty title, and approved controlled values.
3. **Repository-aware validation** confirms ID uniqueness and namespace approval, routing, duplicate status, canonical paths, and relationship targets.
4. **Domain validation** confirms content-family metadata and lifecycle rules.
5. **Publication validation** confirms approval, final content, and publication controls.

Passing an earlier layer does not imply success at a later layer.

## 16. Publication Lifecycle

A typical lifecycle is:

1. draft content using the core contract;
2. classify it as repository-compatible;
3. perform repository-aware and domain validation;
4. resolve identifier, routing, duplicate, and relationship issues;
5. obtain the approvals required by repository governance;
6. publish through the applicable controlled process; and
7. maintain, supersede, or archive the artifact.

Existence in the repository does not by itself make content authoritative. Status and governance determine authority.

## 17. Governance

The repository owner or delegated architecture authority governs this standard. Content-family owners govern approved extensions within their scope. Reviewers must evaluate correctness, source support, compatibility, lifecycle status, and downstream impact.

Automated tools may draft, lint, and validate metadata, but they must not independently create namespaces, approve controlled values, or claim publication authority unless a separately governed automation process explicitly grants it.

## 18. Extension Rules

An extension may add flat supplemental fields or a domain-specific controlled-value registry when it:

- serves a documented retrieval, governance, or operational need;
- does not duplicate an existing field;
- defines value syntax and validation;
- identifies its scope and authority;
- remains compatible with the four core fields and their order; and
- includes migration and backward-compatibility considerations.

Extensions must not introduce nested YAML or redefine shared metadata governance. Concepts that do not need structured retrieval should remain in the document body.

## 19. Change Control

Changes to core fields, their order, identifier governance, flatness, readiness definitions, or registry semantics require a major version and explicit architecture review. Backward-compatible additions to registries or supplemental guidance require a minor version. Corrections and clarifications require a patch version.

Every proposed change must identify affected artifacts, validators, templates, adapters, indexes, and migration needs before approval.

## 20. Backward Compatibility

Historical metadata may contain older field orders, nested relationships, shorter versions, transitional object types, or legacy statuses. Those artifacts may remain unchanged until materially revised or selected for migration.

Compatibility handling must:

- preserve useful historical meaning;
- avoid assigning new IDs without repository validation;
- avoid silently changing lifecycle meaning;
- document mappings from legacy values to current values;
- update dependencies when a canonical object changes; and
- distinguish accepted legacy content from newly compliant content.

New artifacts must use this standard rather than copying legacy exceptions.

## 21. Examples

### 21.1 Minimal repository-compatible draft

```yaml
---
title: Example Standard
id:
object_type: standard
status: needs-review
version: "1.0.0"
---
```

The blank ID signals that repository-aware assignment is unresolved. This artifact is not repository-validated.

### 21.2 Validated learning record

```yaml
---
title: Example Training Lesson
id: LRN-123
object_type: learning-record
status: completed
version: "1.1.0"
date_completed: 2026-08-04
provider: Example Provider
skills:
  - analytical-thinking
  - requirements-analysis
references:
  - SRC-123
---
```

This example is valid only if the ID, namespace, provider, date, skills, and relationship have been confirmed.

### 21.3 Omit unsupported optional metadata

```yaml
---
title: Undated Learning Record
id:
object_type: learning-record
status: needs-review
version: "1.0.0"
---
```

Do not add blank `date_completed`, `provider`, `skills`, or `references` fields.

## 22. Glossary

**Controlled value**: A value selected from an approved registry.

**Core field**: One of `title`, `id`, `object_type`, and `status`.

**Flat YAML**: A top-level mapping whose values are scalars or lists and that contains no nested mappings.

**Managed artifact**: A durable Markdown knowledge object governed by repository standards.

**Namespace**: An approved identifier family with defined syntax and assignment authority.

**Repository-compatible**: Structurally aligned and suitable for repository review.

**Repository-validated**: Confirmed through repository-aware checks for identifiers, routing, controlled values, duplicates, and applicable relationships.

**Supplemental metadata**: Meaningful, supported metadata added after the four core fields.

## 23. Revision History

| Version | Status | Summary |
|---|---|---|
| `1.0.0` | `needs-review` | Initial repository-wide draft establishing the centralized canonical metadata contract. |
