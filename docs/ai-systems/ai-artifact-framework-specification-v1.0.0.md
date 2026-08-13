---
title: AI Artifact Framework Specification
id:
object_type: framework
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/ai-systems/ai-artifact-framework-specification-v1.0.0.md
---

# AI Artifact Framework Specification

## 1. Purpose

The AI Artifact Framework defines the shared parent contract for reusable AI-system artifacts that can be created, reviewed, packaged, validated, and composed into managed AI systems.

The framework covers two responsibility concepts:

- Knowledge Files: what the AI system knows.
- Behavioral Files: what the AI system does.

These are framework responsibilities, not new universal repository object types.

## 2. Scope

This framework applies to new or materially revised Knowledge Files and Behavioral Files created under the Priority 1 Knowledge & Behavioral File Builder initiative.

The framework defines:

- responsibility separation;
- repository metadata inheritance;
- provenance expectations;
- lifecycle and version posture;
- repository packaging;
- conceptual relationship semantics;
- Builder architecture;
- targeted gap-interview behavior;
- Converter v3.0.0 usage;
- Validator v1 boundary;
- AI System composition;
- end-to-end artifact lifecycle;
- human review expectations; and
- deferred boundaries.

It does not implement publication automation, relationship validation, new ID namespaces, new object types, Validator v2, or repository-wide migration.

## 3. Authority

The Metadata Standard (`ARC-MET-001`) at `docs/architecture/03-metadata-standard.md` is the sole repository metadata, object-type, lifecycle, and identifier-governance authority.

This framework is subordinate to `ARC-MET-001`. It does not redefine the universal core, controlled values, lifecycle, identifier governance, readiness terminology, or metadata authority.

The YAML Markdown Instructions Converter v3.0.0 is the canonical conversion and normalization reference for producing repository-compatible YAML Markdown artifacts.

Validator v1 is the current external validation boundary.

Do not use `docs/architecture/repository-metadata-standard.md` as authority.

## 4. Artifact Responsibility Model

The common model is:

```text
AI Artifact Framework
  -> Knowledge File
     -> what the AI system knows
  -> Behavioral File
     -> what the AI system does
```

Knowledge Files and Behavioral Files inherit the same repository metadata expectations but have different content responsibilities.

## 5. Knowledge and Behavior Separation

Knowledge content records durable context.

Behavior content records reusable execution.

Use this separation rule:

- put what is true or known in Knowledge Files;
- put what to do or how to execute in Behavioral Files.

Limited cross-reference is allowed. Large duplicated sections are not.

## 6. Metadata Inheritance

Managed AI artifacts use YAML front matter governed by `ARC-MET-001`.

Every managed artifact begins with the universal core fields in this order:

1. `title`
2. `id`
3. `object_type`
4. `status`

Knowledge Files use the approved canonical object type `reference`.

Behavioral Files use the approved canonical object type `prompt` when they are governed executable or reusable instruction artifacts defined by the Behavioral File Specification.

Not every `reference` artifact is a Knowledge File. Not every `prompt` artifact is a Behavioral File.

Unsupported metadata must be omitted or left unresolved according to `ARC-MET-001` and Converter v3.0.0 rules.

## 7. Identity and Namespace Boundary

This framework does not approve new ID namespaces, prefixes, allocation sequences, or ID registries.

Preserve valid supplied IDs. Do not invent IDs. Do not claim uniqueness without repository-aware validation. When governed identity is unresolved, leave it unresolved where allowed or request clarification.

## 8. Provenance and Source Expectations

AI artifacts should identify the source basis for their content when source evidence matters.

Source basis may include:

- existing repository artifacts;
- user-provided Markdown drafts;
- approved specifications;
- production precedent;
- durable domain references; or
- explicit Repository Owner decisions.

Do not convert unsupported assumptions into governed content. Ambiguity should be flagged rather than silently resolved.

## 9. Lifecycle and Version Posture

Lifecycle status uses the universal lifecycle governed by `ARC-MET-001`.

Governed semantic versions use quoted three-part form:

```yaml
version: "MAJOR.MINOR.PATCH"
```

Do not invent versions solely to populate metadata. Use a new version for substantive alignment rather than overwriting historical evidence.

## 10. Repository Packaging

Use existing domain conventions:

```text
docs/<domain>/knowledge/
docs/<domain>/behavior/
docs/ai-systems/<domain>/
```

Reusable framework and specification documentation belongs under the existing `docs/ai-systems/` area unless a later approved architecture decision establishes a different location.

Do not create a broad new hierarchy such as `docs/ai-artifacts/` for Priority 1.

## 11. Relationship Semantics

Relationship meaning may be described conceptually by this framework.

AI System Specifications may compose AI artifacts through existing dependency mechanisms:

```text
AI System Specification
  -> knowledge_dependencies
     -> Knowledge File artifacts
  -> behavior_dependencies
     -> Behavioral File artifacts
```

Supported conceptual shapes include:

- one Knowledge File to one Behavioral File;
- one Knowledge File to multiple Behavioral Files;
- multiple Knowledge Files to one Behavioral File; and
- multiple Knowledge Files plus multiple Behavioral Files to one AI System.

Relationship validation is not part of Priority 1. Do not create `relationships.yaml`, relationship-validator rules, or invented dependency IDs.

## 12. Builder Architecture

The builder model is:

```text
AI Artifact Builder
  -> Knowledge File Builder
  -> Behavioral File Builder
```

The common Builder model supports:

- artifact-type selection;
- source review;
- targeted gap interview when needed;
- content drafting;
- Knowledge/Behavior responsibility separation;
- routing through Converter v3.0.0;
- Validator v1 checks where applicable;
- human review;
- repository integration after authorization;
- optional AI System composition; and
- optional production deployment outside this framework.

Builders must not duplicate Converter v3.0.0 metadata-governance logic.

## 13. Gap-Interview Model

Ask targeted questions only when material information is missing.

Potential question dimensions include:

- purpose;
- source or domain;
- intended AI system;
- audience;
- Knowledge versus Behavior classification;
- scope;
- operational constraints;
- required outputs;
- dependencies; and
- unresolved governed metadata.

If source content is sufficient, proceed without an interview.

## 14. Converter v3.0.0 Role

Converter v3.0.0 is the external transformation and normalization layer.

It should:

- preserve source meaning;
- apply repository metadata structure;
- flag unresolved governed metadata;
- produce repository-compatible YAML Markdown where possible; and
- avoid invented IDs, object types, lifecycle values, versions, publication behavior, or validation claims.

Framework and builder artifacts should reference Converter v3.0.0 instead of restating its full metadata logic.

## 15. Validator v1 Boundary

Validator v1 is external.

Current baseline:

- version `0.4.2`;
- result schema `0.2.0`;
- 28 released rules.

Priority 1 artifacts should be compatible with Validator v1-supported checks where applicable.

Current Validator v1 limitations include:

- no Knowledge-specific validator;
- no Behavioral-specific validator;
- no relationship validation;
- no namespace allocation;
- no historical ID ledger; and
- no publication eligibility validation.

These limitations do not block Priority 1.

## 16. AI System Composition

Knowledge and Behavioral artifacts support AI Systems but do not override AI System Specifications.

AI System Specifications define authoritative system-level behavior, responsibilities, controls, dependencies, limitations, and implementation contracts. Knowledge Files provide durable context. Behavioral Files provide reusable execution behavior.

Composition may be demonstrated through stable dependency metadata only when governed IDs exist. Otherwise, describe composition in artifact prose and closeout evidence without false dependency metadata.

## 17. End-to-End Lifecycle

The repeatable artifact lifecycle is:

```text
Idea / Requirement
  -> Artifact-Type Selection
  -> Gap Interview, only if needed
  -> Draft Content
  -> YAML Markdown Instructions Converter v3.0.0
  -> Repository-Compatible Artifact
  -> Validator v1
  -> Human Review
  -> Repository Integration
  -> AI System Composition
  -> Optional Production Deployment
```

Knowledge and Behavioral Files may be created independently, sequentially, or as a paired set.

## 18. Human Review

Finalized AI artifacts should pass:

1. responsibility-boundary review;
2. metadata and Converter review;
3. Validator v1 checks where applicable;
4. no-invented-governance review;
5. repository packaging and path review;
6. relationship or dependency review; and
7. human content-quality review.

Do not create an excessive multi-stage approval lifecycle.

## 19. Quality Principles

Knowledge Files should be evaluated for:

- domain accuracy;
- durability and reusability;
- clarity;
- scope discipline;
- low behavioral duplication; and
- provenance or evidence quality where applicable.

Behavioral Files should be evaluated for:

- execution clarity;
- workflow completeness;
- decision logic;
- error handling;
- output consistency;
- low knowledge duplication; and
- appropriate dependency use.

Both should preserve repository-compatible metadata, concise meaningful supplemental fields, clear scope, maintainability, and portability.

## 20. Deferred Scope

Priority 1 does not implement:

- Validator v2;
- new object types;
- `namespaces.yaml`;
- `relationships.yaml`;
- `id-allocations.yaml`;
- `domain-tokens.yaml`;
- new ID namespace policy;
- relationship validator rules;
- publication automation;
- repository-wide migration;
- historical cleanup;
- mass AI-system conversion;
- CI expansion;
- AIS 4B; or
- production GPT deployment.

## 21. Final Rule

Use the smallest governed structure that keeps Knowledge, Behavior, and AI System composition reusable, reviewable, and repository-compatible without inventing new repository governance.
