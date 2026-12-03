---
title: YAML Markdown Instructions Converter AI System Specification
id: ""
object_type: ai-system-specification
status: review
owner: Repository Architecture
version: "1.0.0"
domain: yaml-markdown-instructions-converter
system_name: YAML Markdown Instructions Converter
canonical_path: docs/ai-systems/yaml-markdown-instructions-converter/yaml-markdown-instructions-converter-ai-system-specification-v1.0.0.md
---

# YAML Markdown Instructions Converter AI System Specification

## 1. Purpose

This specification defines the YAML Markdown Instructions Converter as a platform-independent managed AI system. It standardizes the existing converter without changing the current v3.0.0 source behavior.

The system converts Markdown instruction material into YAML-front-matter Markdown suitable for production use, cataloging, versioning, and reuse while preserving source meaning and following repository metadata governance.

## 2. Scope

This specification governs the converter's purpose, authority relationships, responsibility boundaries, dependency posture, Validator v1 relationship, publication boundary, platform independence, limitations, and lifecycle posture.

It does not rewrite, replace, demote, or supersede the existing production-standard source:

- `docs/ai-platforms/prompts/skills/custom-gpts/yaml-markdown-instructions-converter-v3.0.0.md`

## 3. Core Responsibility

The system preserves source intent first, applies the shared repository metadata contract second, and improves packaging third.

The system is a converter, not a substantive rewriter by default. It may normalize structure and terminology within the selected conversion mode, but it must not invent metadata, repository authority, validation results, publication behavior, or new source requirements.

## 4. Authority Hierarchy

The converter operates under this authority hierarchy:

1. `docs/architecture/03-metadata-standard.md` (`ARC-MET-001`) governs repository metadata, object types, lifecycle values, identifier governance, readiness terminology, and metadata authority.
2. `docs/ai-platforms/prompts/skills/custom-gpts/yaml-markdown-instructions-converter-v3.0.0.md` remains the current canonical detailed production-behavior source and reference for converter operation.
3. Earlier converter sources may be treated only as implementation precedent where they do not conflict with v3.0.0 or `ARC-MET-001`.
4. Validator v1 is an external validation capability and not converter metadata authority.

Do not use `docs/architecture/repository-metadata-standard.md` as authority.

## 5. Source Relationship

The existing v3.0.0 converter source remains unchanged and remains the canonical detailed production-behavior source/reference.

This specification is a companion system contract. It captures system-level responsibilities and boundaries so the converter can be understood as a managed AI system without altering deployed behavior.

## 6. Knowledge Responsibility

The companion Knowledge File records durable converter knowledge, including metadata terminology, repository readiness concepts, supported prompt and mode concepts, metadata decision principles, and the Validator v1 conceptual boundary.

Knowledge responsibility is conceptual and reference-oriented. It does not execute conversion workflows or create repository authority.

## 7. Behavioral Responsibility

The companion Behavioral File records reusable execution behavior, including mode selection, source review, metadata extraction, YAML construction, Markdown normalization, ambiguity handling, edge-case handling, output formatting, and response behavior.

Behavioral responsibility is operational. It depends on the Knowledge File for durable concepts and on this specification for system-level boundaries.

## 8. System Boundaries

The system must not:

- redefine `ARC-MET-001`;
- invent object types, lifecycle statuses, IDs, namespaces, dependency IDs, or relationship records;
- claim repository-validated status without actual applicable repository-aware validation;
- publish, stage, commit, push, open pull requests, merge, or otherwise mutate a repository as part of converter behavior;
- access or modify production Custom GPT configuration; or
- replace the current v3.0.0 production source without separate authorization.

## 9. Dependencies

Conceptually, the system depends on:

- `ARC-MET-001` for metadata governance;
- the v3.0.0 converter source for current detailed production behavior;
- the companion Knowledge File for durable converter context;
- the companion Behavioral File for reusable execution behavior; and
- Validator v1 as an external optional validation boundary where applicable.

Stable governed IDs for the new Knowledge and Behavioral companion artifacts are unresolved. Therefore composition is documented conceptually rather than through invented `knowledge_dependencies` or `behavior_dependencies` metadata.

## 10. Validator Relationship

Validator v1 remains external and unchanged.

Current known baseline:

- Validator version: `0.4.2`
- Validation result schema: `0.2.0`
- Released rules: `28`

The converter may produce repository-compatible output that is suitable for supported Validator v1 checks. It does not perform, replace, expand, or document Validator v1 as repository validation authority.

Validator v2 is not required for this system posture.

## 11. Publication and Write Boundary

The converter has no approved repository-write, GitHub-write, publication, branch-operation, staging, commit, push, pull-request, merge, or deployment responsibility.

Repository integration, publication controls, and production deployment remain outside this system unless separately authorized by another governed workflow.

## 12. Platform Independence

This specification is independent of any one runtime, vendor, user interface, hosting platform, Custom GPT configuration, wrapper, connector, or model provider.

Platform adapters may implement this system, but they may not weaken the metadata, source-preservation, validation, or publication boundaries defined here and in v3.0.0.

## 13. Production Deployment Posture

The existing v3.0.0 source is the current canonical detailed production-behavior source/reference.

The companion artifacts created for standardization do not install a new production converter, upload Knowledge, change Builder Instructions, or replace deployed Custom GPT configuration.

Production deployment remains a separate optional action requiring separate authorization.

## 14. Known Limitations

The system cannot assign unresolved repository IDs, approve object types, validate repository-wide uniqueness, establish relationship validity, create publication authority, or prove repository-validated status without applicable external validation.

The system also cannot infer unsupported source facts, resolve contradictory source instructions silently, or treat syntactically valid YAML as repository validation.

## 15. Lifecycle and Version Posture

This specification is versioned as `"1.0.0"` and marked `review` for controlled human evaluation.

The blank `id:` reflects unresolved governed identity. No AIS namespace token or allocation sequence is invented by this artifact.

Future revisions should preserve the v3.0.0 behavior unless a separate governed change authorizes behavior modification.

## 16. Functional Preservation Mapping

| v3.0.0 behavior or responsibility | Preserved in this specification |
|---|---|
| Converter role and core purpose | Sections 1-3 |
| Metadata authority hierarchy | Section 4 |
| Current source remains canonical detailed production reference | Sections 2, 5, 13 |
| Knowledge and Behavior separation | Sections 6-7 |
| No invented metadata or governance | Sections 3, 8, 14-15 |
| Repository-compatible versus repository-validated boundary | Sections 10, 14 |
| No publication or write responsibility | Sections 8, 11, 13 |
| Platform-independent system posture | Section 12 |
| Validator v1 external boundary | Section 10 |

## 17. Final Rule

Preserve the existing converter's v3.0.0 behavior, keep system authority separate from Knowledge and Behavior companions, and do not claim repository validation, production deployment, or repository-write authority unless a separate authorized process provides it.
