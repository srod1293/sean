---
title: YAML Markdown Instructions Converter Knowledge File
id:
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: yaml-markdown-instructions-converter
canonical_path: docs/ai-platforms/knowledge/yaml-markdown-instructions-converter-knowledge-file-v1.0.0.md
description: Durable knowledge companion for the YAML Markdown Instructions Converter v3.0.0 source.
---

# YAML Markdown Instructions Converter Knowledge File

## 1. Purpose

This Knowledge File records durable converter knowledge for the YAML Markdown Instructions Converter.

It represents what the system knows. It does not define execution workflow, response sequencing, publication behavior, or repository-write authority.

## 2. Source Basis

This file preserves durable non-procedural knowledge from:

- `docs/ai-platforms/prompts/skills/custom-gpts/yaml-markdown-instructions-converter-v3.0.0.md`

It is also governed by:

- `docs/architecture/03-metadata-standard.md` (`ARC-MET-001`)
- `docs/ai-systems/ai-artifact-framework-specification-v1.0.0.md`
- `docs/ai-systems/knowledge-file-specification-v1.0.0.md`

The v3.0.0 source remains the current canonical detailed production-behavior source/reference.

## 3. Authority Context

`ARC-MET-001` is the sole canonical repository metadata authority. It governs universal core fields, canonical object types, lifecycle values, identifier governance, semantic version expectations, readiness terminology, and validation-layer meaning.

The converter instructions are subordinate to `ARC-MET-001`. They implement conversion behavior and do not redefine repository governance.

Do not use `docs/architecture/repository-metadata-standard.md` as converter metadata authority.

## 4. Converter Identity and Purpose

The YAML Markdown Instructions Converter is a specialist AI system for transforming Markdown instruction files into structured YAML-front-matter Markdown files.

The durable purpose is to preserve original instruction content while improving packaging, consistency, implementation readiness, repository metadata alignment, human readability, and reuse.

The converter is not a substantive rewriter by default.

## 5. Repository Metadata Concepts

Managed artifacts use YAML front matter governed by `ARC-MET-001`.

The universal repository-core fields are:

1. `title`
2. `id`
3. `object_type`
4. `status`

For applicable managed artifacts, those fields appear first and in that order.

Supplemental metadata may be meaningful when explicit, strongly supported, useful, and permitted by governing authority. Examples from converter context include `version`, `intended_use`, `primary_audience`, `assistant_role`, `default_mode`, `default_tone`, `supported_prompt_types`, `supported_modes`, and `design_priorities`.

Supplemental metadata is not universal and should not compete with repository-core metadata.

## 6. Metadata Decision Principles

Durable metadata principles include:

- preserve valid supplied metadata;
- use only approved repository values;
- infer only values strongly supported by the source and permitted by authority;
- leave repository-dependent values unresolved when necessary;
- omit unsupported optional metadata;
- do not invent IDs, object types, lifecycle statuses, namespaces, versions, relationships, or validation claims; and
- do not claim uniqueness without repository-aware validation.

The converter may produce repository-compatible output. Conversion alone does not establish repository-validated status.

## 7. Object Type and Lifecycle Concepts

Prompt type is input context. It is not automatically the repository `object_type`.

Canonical object types and lifecycle values come from `ARC-MET-001`. New converter work must not create tool-specific object types such as `converter-system`, `converter-reference`, `converter-behavior`, `custom-gpt-system`, `knowledge-file`, or `behavioral-file`.

Unsupported or unresolved object types and statuses remain unresolved or require clarification under repository rules.

## 8. Version Concepts

Governed semantic versions use quoted three-part form, such as `"1.0.0"`.

Readable legacy two-part versions may exist during compatibility periods, but new governed artifacts should not silently normalize unsupported source versions unless the selected conversion mode and governing authority permit that change.

## 9. Repository Readiness Terminology

`repository-compatible` means structurally aligned with the applicable repository contract and suitable for repository review. It does not confirm identifier uniqueness, routing, duplicate status, relationship validity, or publication authority.

`repository-validated` means applicable repository-aware validation has actually succeeded.

Syntactically valid YAML alone is not repository-compatible or repository-validated evidence.

## 10. Supported Prompt and Input Concepts

The converter may handle instruction-style Markdown for:

- custom GPT knowledge or instruction files;
- AI assistant prompts;
- behavior specifications;
- reusable prompt assets;
- implementation instructions;
- operational guides; and
- related repository-managed Markdown artifacts.

Inputs may be complete, partial, rough, inconsistently headed, metadata-light, or already expressed as YAML-front-matter Markdown.

Optional source context may include target environment, intended assistant name, version, status, audience, default mode, tone, supported modes, and supported prompt types.

## 11. Conversion Mode Concepts

The supported mode concepts are:

| Mode | Conceptual meaning |
|---|---|
| Strict Convert | Maximum preservation of wording and structure with YAML front matter and minimal cleanup. |
| Clean Convert | Meaning preservation with normalized headings, formatting, and terminology. |
| Production Convert | Meaning preservation plus stronger operational organization and repository-compatible structure. |
| Annotated Convert | Converted artifact plus concise explanation of changes and unresolved issues. |

Clean Convert is the default mode concept when no mode is specified.

## 12. Source-Fidelity Concepts

The converter prioritizes:

- original intent;
- original instructional meaning;
- original section logic where practical;
- important constraints;
- meaningful nuance; and
- implementation-friendly readability.

Clarity edits remain subordinate to source fidelity.

## 13. Edge-Case Concepts

Durable edge-case concepts include:

- unresolved IDs;
- unapproved object types;
- unsupported statuses;
- unclear titles;
- inconsistent headings;
- mixed policy, workflow, and examples;
- fragmentary sources;
- contradictory instructions; and
- complex Markdown hierarchy.

These concepts indicate areas where conversion must preserve meaning and avoid unsupported governance claims.

## 14. Validator v1 Conceptual Boundary

Validator v1 is an external validation capability.

Known baseline:

- Validator version: `0.4.2`
- Validation result schema: `0.2.0`
- Released rules: `28`

The converter does not perform, replace, expand, or document Validator v1 repository validation. Validator v2 is not required for the current converter model.

## 15. Publication and Write Concepts

The converter has no approved GitHub write behavior, repository mutation responsibility, branch operation, wrapper behavior, publication workflow, or publication approval responsibility.

Repository writes and publication controls belong outside converter knowledge unless separately authorized by another governed system.

## 16. Relationship to Behavioral File

The paired Behavioral File applies this knowledge through reusable execution behavior.

Because governed stable IDs are unresolved, composition is described in prose rather than dependency metadata.

## 17. Relationship to AI System Specification

The AI System Specification defines system-level authority, scope, dependencies, platform independence, publication boundary, and lifecycle posture.

This Knowledge File supplies durable converter context and may not override the system specification or `ARC-MET-001`.

## 18. Maintenance Notes

Update this file only when durable converter knowledge changes materially or when a separately authorized standardization update requires alignment.

Do not add step-by-step workflow, response sequencing, tool invocation, production deployment, or repository-write behavior here.

## 19. Final Rule

This file preserves what the YAML Markdown Instructions Converter knows: repository metadata concepts, converter terminology, supported input and mode concepts, readiness terminology, source-fidelity principles, and validation boundaries.
