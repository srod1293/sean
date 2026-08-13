---
title: Knowledge File Specification
id:
object_type: standard
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/ai-systems/knowledge-file-specification-v1.0.0.md
---

# Knowledge File Specification

## 1. Purpose

This specification defines the Knowledge File responsibility within the AI Artifact Framework.

A Knowledge File records what an AI system knows. It is durable, reusable reference content that can support one or more Behavioral Files or AI System Specifications.

Knowledge File is a framework responsibility concept. It is not a universal repository object type.

## 2. Authority

The Metadata Standard (`ARC-MET-001`) at `docs/architecture/03-metadata-standard.md` governs universal metadata, controlled object types, lifecycle, readiness terminology, and identifier governance.

Knowledge Files use the approved canonical object type `reference`.

Do not create or use `knowledge-file` or `knowledge-artifact` as new canonical object types.

Do not use `docs/architecture/repository-metadata-standard.md` as authority.

## 3. Responsibility Boundary

Knowledge Files contain durable knowledge and context.

Use this rule:

```text
Knowledge = what is true / what is known
```

Knowledge Files should be stable enough to support repeated use across prompts, behaviors, reviews, or AI-system composition.

## 4. Includes

Knowledge Files may include:

- concepts;
- definitions;
- terminology;
- domain context;
- principles;
- reference frameworks;
- constraints;
- assumptions;
- evidence or source guidance;
- interpretation rules;
- durable reusable knowledge; and
- domain-specific knowledge needed by an AI system.

## 5. Excludes

Knowledge Files should not primarily contain:

- operational workflows;
- action sequences;
- procedural orchestration;
- tool invocation logic;
- execution decision trees;
- approval mechanics; or
- publication controls.

Those responsibilities belong in Behavioral Files, AI System Specifications, platform adapters, or publication tooling as appropriate.

## 6. Metadata Inheritance

Managed Knowledge Files inherit the universal core from `ARC-MET-001`:

1. `title`
2. `id`
3. `object_type`
4. `status`

For Knowledge Files:

```yaml
object_type: reference
```

Not every `reference` artifact is a Knowledge File. The Knowledge File role must be clear from the artifact purpose and content responsibility.

## 7. Meaningful Supplemental Metadata

Supplemental metadata may be used only when meaningful, source-supported, and permitted by governing authority.

Useful supplemental fields may include:

- `owner`;
- `version`;
- `domain`;
- `canonical_path`;
- `description`;
- `source_basis`;
- `intended_systems`;
- `related_behavior`;
- `tags`; and
- `last_updated`.

Do not emit empty fields merely to complete a template. Do not invent IDs or dependency values.

## 8. Provenance and Source Expectations

Knowledge Files should make their source basis understandable.

Sources may include:

- existing repository knowledge;
- approved domain standards;
- user-provided source documents;
- production precedent;
- explicit Repository Owner decisions; or
- curated reference material.

Separate durable source-supported knowledge from interpretation when that distinction matters.

## 9. Recommended Structure

A Knowledge File should usually include:

1. Purpose
2. Scope
3. Authority or source basis
4. Core concepts
5. Definitions and terminology
6. Domain context
7. Principles or frameworks
8. Constraints and assumptions
9. Interpretation rules
10. Relationship to Behavioral Files or AI Systems
11. Quality and maintenance notes

Omit sections that would be empty or misleading.

## 10. Version Posture

Use quoted three-part semantic versions when governed version metadata is required:

```yaml
version: "MAJOR.MINOR.PATCH"
```

Create a new version for substantive changes rather than overwriting historical evidence.

## 11. AI System Relationship

Knowledge Files support AI Systems by supplying durable context.

They do not define authoritative system behavior, approval controls, publication rules, or platform-adapter mechanics. AI System Specifications remain the system-level authority.

When governed IDs exist, AI System Specifications may reference Knowledge Files through `knowledge_dependencies`. When governed IDs are unresolved, describe composition in prose rather than inventing dependency metadata.

## 12. Behavioral File Relationship

Behavioral Files may depend on Knowledge Files for concepts, terminology, constraints, and domain context.

Do not duplicate large knowledge blocks in Behavioral Files. Behavioral Files should reference or depend on the Knowledge File where practical.

## 13. Converter v3.0.0 Use

The YAML Markdown Instructions Converter v3.0.0 is the external normalization layer for converting drafts into repository-compatible YAML Markdown.

The converter should preserve meaning, apply repository metadata structure, and flag unresolved governed metadata. This specification does not duplicate the converter's full metadata rules.

## 14. Validator v1 Boundary

Validator v1 may verify supported structural, YAML, universal-core, controlled-value, compatibility, and limited path/identity checks where applicable.

Validator v1 does not provide a Knowledge-specific validator, relationship validation, namespace allocation, historical ID ledger, or publication eligibility validation.

These limitations do not block creation of repository-compatible Knowledge Files.

## 15. Ambiguity Handling

If key metadata, source basis, domain scope, intended system, or knowledge/behavior classification is unclear, request clarification or leave governed values unresolved where permitted.

Do not fill uncertainty with invented IDs, object types, statuses, versions, relationships, or provenance.

## 16. Quality Criteria

A Knowledge File is ready for review when it:

- clearly records durable knowledge;
- avoids operational workflow dominance;
- preserves source meaning;
- separates evidence from interpretation where needed;
- uses `object_type: reference`;
- remains subordinate to `ARC-MET-001`;
- avoids invented governance;
- is readable and reusable; and
- is suitable for AI-system composition.

## 17. Concise Example

```yaml
---
title: Example Domain Knowledge File
id:
object_type: reference
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/example/knowledge/example-domain-knowledge-file-v1.0.0.md
---
```

The blank `id:` is permitted only when the artifact is an approved noncanonical draft and identity remains unresolved. This example does not assign a namespace or approve a final ID.

## 18. Final Rule

Knowledge Files preserve what the AI system knows. They should make durable context clear without becoming workflow instructions or repository-governance authorities.
