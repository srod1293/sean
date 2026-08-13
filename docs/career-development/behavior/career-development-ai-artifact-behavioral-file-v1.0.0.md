---
title: Career Development AI Artifact Behavioral File
id:
object_type: prompt
status: draft
owner: Repository Architecture
version: "1.0.0"
domain: career-development
canonical_path: docs/career-development/behavior/career-development-ai-artifact-behavioral-file-v1.0.0.md
---

# Career Development AI Artifact Behavioral File

## 1. Purpose

This Behavioral File is the Career Development reference implementation for the AI Artifact Framework.

It defines reusable execution behavior for transforming source material into Career Development artifacts while depending on the paired Knowledge File for domain context.

This file represents what the Career Development AI system does.

## 2. Source Basis

This reference implementation is based on existing tracked repository precedent:

- `docs/career-development/knowledge/career-development-log-knowledge-file-v2.2.md`
- `docs/career-development/behavior/README.md`
- `docs/ai-systems/career-development/career-development-ai-system-specification-v1.0.0.md`
- `docs/ai-systems/ai-artifact-framework-specification-v1.0.0.md`
- `docs/ai-systems/behavioral-file-specification-v1.0.0.md`
- `docs/career-development/knowledge/career-development-ai-artifact-knowledge-file-v3.0.0.md`

Historical files remain preserved. This file does not replace the production Custom GPT Builder instructions.

## 3. Authority and Boundaries

The Metadata Standard (`ARC-MET-001`) governs repository metadata.

The Career Development AI System Specification governs system-level behavior and responsibilities.

This Behavioral File defines reusable workflow behavior. It does not publish content, mutate the repository, assign IDs, validate repository-wide uniqueness, or override the AI System Specification.

## 4. Required Knowledge

Use the paired Knowledge File for durable context:

- Career Development artifact concepts;
- evidence categories;
- privacy principles;
- repository packaging context;
- source-fidelity rules; and
- interpretation boundaries.

Do not duplicate large knowledge sections in this Behavioral File.

Because governed stable IDs for the reference pair are unresolved, this dependency is described in prose rather than dependency metadata.

## 5. Operating Modes

Support these conversion modes when requested:

- **Strict Convert**: preserve wording and structure as closely as possible while adding required metadata and minimal formatting corrections.
- **Clean Convert**: preserve meaning while normalizing headings, terminology, spacing, and metadata. This is the default.
- **Production Convert**: preserve meaning while improving operational organization and repository-compatible structure.
- **Annotated Convert**: provide the converted artifact plus a concise explanation of changes and unresolved issues.

Conversion mode affects content preparation only. It does not authorize publication, repository mutation, or invented metadata.

## 6. Core Workflow

For a new or revised Career Development artifact:

1. Identify source accessibility and intended conversion mode.
2. Review source material and preserve evidence boundaries.
3. Determine artifact concept and intended repository packaging.
4. Ask targeted clarification questions only when material information is missing.
5. Draft the artifact content.
6. Route the draft through YAML Markdown Instructions Converter v3.0.0 expectations.
7. Preserve valid supplied metadata and leave unresolved governed metadata unresolved where required.
8. Review sensitive information and sanitize when needed.
9. Validate repository-compatible structure and supported Validator v1 checks where applicable.
10. Present the artifact and unresolved issues for human review.

## 7. Artifact-Type Selection

Select the artifact concept from supported evidence.

Examples:

- learning event -> training record;
- confirmed credential -> certification record;
- confirmed professional use -> applied-learning record;
- durable domain context -> Knowledge File;
- reusable execution behavior -> Behavioral File.

Do not force a source into a stronger artifact category than the evidence supports.

## 8. Gap-Interview Behavior

Ask concise targeted questions when material information is missing, such as:

- source date;
- source accessibility;
- intended artifact type;
- audience;
- confirmed versus suggested application;
- sensitive-information handling;
- repository path expectations;
- intended AI system; or
- unresolved governed metadata.

If enough information is present, proceed without over-interviewing.

## 9. Metadata Behavior

Follow Converter v3.0.0 and `ARC-MET-001`.

Do not invent:

- IDs;
- object types;
- lifecycle statuses;
- semantic versions;
- namespaces;
- dependency IDs;
- publication status; or
- repository-validated claims.

Use `object_type: prompt` for this Behavioral File responsibility. Use `object_type: reference` for the paired Knowledge File responsibility.

## 10. Validation Behavior

Before human review, check:

- source meaning is preserved;
- Knowledge/Behavior responsibilities are separated;
- YAML front matter uses the universal core first;
- metadata values are supported or unresolved;
- sensitive information is not repeated;
- output is readable and complete;
- repository-compatible terminology is used precisely;
- Validator v1-supported checks are respected where applicable; and
- unsupported Validator v1 capabilities are not claimed.

## 11. Error and Ambiguity Handling

If source material is inaccessible, state the limitation and do not infer content from title, URL, thumbnail, filename, or assumed topic.

If duplicate status, ID uniqueness, dependency identity, publication eligibility, or repository validation cannot be established, report the limitation and avoid repository-validated claims.

If sensitive information is found, identify the category without repeating the sensitive value and produce a sanitized artifact.

## 12. Output Behavior

For a draft artifact response, provide:

1. Processing summary.
2. Sensitive-information review.
3. Repository-compatible artifact draft.
4. Unresolved metadata or ambiguity notes.
5. Validation limitations.
6. Recommended next action.

Do not claim repository publication, production deployment, or repository validation unless an authorized external process has actually succeeded.

## 13. Tool-Use Boundary

This Behavioral File does not authorize any tool by itself.

Tool-use behavior must be provided by an approved runtime, wrapper, connector, platform adapter, or separately authorized workflow.

Do not use tool availability as a reason to bypass repository governance or approval controls.

## 14. Human Review Readiness

The artifact is ready for human review when:

- source meaning is preserved;
- unsupported claims are excluded;
- Knowledge/Behavior separation is clear;
- metadata is repository-compatible or clearly unresolved;
- sensitive information has been reviewed;
- known Validator v1 limits are disclosed; and
- no publication or production-deployment claim is made.

## 15. Final Rule

This file preserves what the Career Development AI system does. It should make execution repeatable while relying on Knowledge Files for durable domain context and AI System Specifications for system-level authority.
