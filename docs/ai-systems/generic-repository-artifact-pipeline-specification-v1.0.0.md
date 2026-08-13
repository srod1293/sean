---
title: Generic Repository Artifact Pipeline Specification
id:
object_type: framework
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/ai-systems/generic-repository-artifact-pipeline-specification-v1.0.0.md
---

# Generic Repository Artifact Pipeline Specification

## 1. Purpose

This specification defines the canonical process for creating, reviewing, validating, and integrating governed repository artifacts from an idea or existing source.

The pipeline operationalizes the AI Artifact Framework without creating new repository governance.

## 2. Scope

This specification applies when a repository artifact is created, aligned, or prepared for controlled integration through the approved AI Artifact Framework pipeline.

The pipeline covers:

- intake;
- classification;
- targeted gap resolution;
- draft creation;
- YAML Markdown Instructions Converter v3.0.0 handoff;
- repository-compatible review;
- Validator v1 routing where applicable;
- human review;
- repository packaging;
- controlled repository integration handoff;
- optional AI System composition;
- optional production deployment handoff; and
- closeout.

It does not implement publication automation, Validator v2, new registries, new object types, namespace governance, relationship validation, ID allocation, repository-wide migration, CI expansion, or a workflow-engine application.

## 3. Relationship to Priority 1

Priority 1 defines the AI Artifact Framework, Knowledge File Specification, Behavioral File Specification, and Career Development reference implementation.

This pipeline consumes those approved artifacts:

- `docs/ai-systems/ai-artifact-framework-specification-v1.0.0.md`
- `docs/ai-systems/knowledge-file-specification-v1.0.0.md`
- `docs/ai-systems/behavioral-file-specification-v1.0.0.md`
- `docs/career-development/knowledge/career-development-ai-artifact-knowledge-file-v3.0.0.md`
- `docs/career-development/behavior/career-development-ai-artifact-behavioral-file-v1.0.0.md`

The Metadata Standard (`ARC-MET-001`) at `docs/architecture/03-metadata-standard.md` remains the repository metadata authority. Do not use `docs/architecture/repository-metadata-standard.md` as authority.

## 4. Supported Entry Modes

The pipeline supports three entry modes:

| Mode | Use when | Primary input |
|---|---|---|
| Idea Mode | The user supplies a rough need, concept, or desired artifact outcome. | Idea, goal, notes, or oral brief. |
| Existing Source Mode | The user supplies source material to transform into a governed artifact. | Existing document, transcript, prompt, notes, or reference source. |
| Alignment Mode | The user supplies an existing artifact that should be normalized to repository-compatible form. | Draft artifact, older artifact, or reference implementation. |

Output shape may be:

- Single Artifact.
- Paired Knowledge + Behavioral Artifacts.

Single and paired outputs are not separate governance modes.

## 5. Artifact Classification and Routing

The classification stage determines the artifact responsibility and repository route.

Possible routing results:

| Routing result | Meaning | Repository metadata posture |
|---|---|---|
| Knowledge File | Durable context, facts, constraints, source interpretation, or reusable knowledge. | `object_type: reference` |
| Behavioral File | Reusable execution instructions, roles, workflows, controls, or operating behavior. | `object_type: prompt` |
| Knowledge + Behavioral pair | Source contains both durable knowledge and reusable behavior that should be separated. | `reference` plus `prompt` |
| Other governed artifact | Source maps to an already approved repository artifact type. | Existing approved object type only |
| Clarification required | Classification cannot be determined from available evidence. | Stop for targeted clarification |
| Governance decision required | The requested artifact needs a new type, registry, rule, or authority. | Stop |

Knowledge File means what the AI system knows. Behavioral File means what the AI system does.

Do not infer the inverse: not every `reference` artifact is a Knowledge File, and not every `prompt` artifact is a Behavioral File.

## 6. Targeted Gap Resolution

Ask targeted questions only when material information is missing.

Potential dimensions:

- purpose;
- domain;
- source or provenance;
- intended AI system;
- audience;
- Knowledge versus Behavior boundary;
- required output;
- workflow constraints;
- dependency needs;
- target repository path; and
- unresolved governed metadata.

If the source material is sufficient, proceed without a gap interview.

## 7. Draft-Generation Boundary

The drafting layer may:

- preserve source meaning;
- create substantive artifact content;
- separate Knowledge and Behavior responsibilities;
- organize sections;
- identify unresolved questions; and
- prepare material for Converter v3.0.0.

The drafting layer must not:

- invent governed IDs;
- invent object types;
- invent lifecycle values;
- invent relationships;
- claim repository validation;
- mutate repository state; or
- duplicate Converter v3.0.0 metadata-governance rules.

## 8. Converter v3.0.0 Handoff

The YAML Markdown Instructions Converter v3.0.0 is the external normalization layer.

Default pipeline mode is Clean Convert unless source preservation or explicit user intent requires another supported mode.

Handoff input:

- draft content;
- artifact classification;
- known metadata;
- unresolved metadata; and
- conversion mode.

Handoff output:

- YAML Markdown artifact;
- repository-compatible candidate; and
- unresolved governed metadata surfaced honestly.

Do not modify Converter v3.0.0 as part of this pipeline.

## 9. Repository-Compatible Gate

Repository-compatible means structurally and semantically aligned with applicable repository metadata and artifact rules, suitable for validation and human review.

Required checks:

- valid YAML front matter;
- canonical repository core;
- approved `object_type`;
- governed lifecycle usage;
- no invented identity;
- no invented relationships;
- plausible repository routing; and
- explicit limitations.

Repository-compatible does not mean repository-validated.

## 10. Validator v1 Routing

Validator v1 remains external and unchanged.

Current Validator v1 baseline:

- version: `0.4.2`;
- result schema: `0.2.0`;
- released rules: `28`.

Use Validator v1 when an explicit file exists and the artifact falls within supported validation behavior.

The pipeline records:

- file checked;
- command used;
- result;
- supported errors or warnings;
- corrections required; and
- unsupported checks or limitations.

Validator v1 does not provide:

- Knowledge-specific family validation;
- Behavioral-specific family validation;
- relationship validation;
- namespace allocation;
- historical ID ledger validation;
- publication eligibility; or
- Validator v2 behavior.

## 11. Human-Review Gate

Use one standard human-review gate:

```text
READY FOR CONTROLLED INTEGRATION
```

Review dimensions:

- source fidelity;
- Knowledge/Behavior responsibility boundary;
- metadata correctness;
- no invented governance;
- Validator result or limitation;
- path and routing;
- dependency semantics;
- content quality; and
- maintainability.

Avoid redundant review gates.

## 12. Repository Packaging and Routing

Use existing repository conventions:

```text
docs/<domain>/knowledge/
docs/<domain>/behavior/
docs/ai-systems/<domain>/
```

Other artifact types use their already governed locations.

Do not create a broad new hierarchy such as `docs/repository-artifacts/`, `docs/generated-artifacts/`, or `docs/ai-artifacts/`.

## 13. Repository Integration Handoff

Controlled integration may include:

- feature branch;
- exact-file staging;
- staged-diff review;
- commit;
- push;
- PR;
- PR boundary verification;
- merge; and
- post-merge synchronization.

These are handoff procedures only. Each state-changing repository operation requires separate applicable authorization.

## 14. AI System Composition Handoff

AI System composition is optional.

Use existing AI System Specification concepts:

- `knowledge_dependencies`;
- `behavior_dependencies`.

Do not invent dependency IDs. If IDs are unresolved, document composition conceptually and omit governed dependency metadata where required.

## 15. Optional Production Deployment Boundary

Production deployment is optional and downstream.

Examples include:

- Custom GPT installation;
- knowledge upload;
- instruction installation; and
- platform configuration.

Repository artifact completion does not require production deployment unless a future objective explicitly authorizes and requires it.

## 16. Completion and Closeout Model

Routine pipeline runs may end with:

- repository-compatible artifact ready for review;
- reviewed artifact ready for controlled integration;
- integrated artifact;
- composed artifact;
- deployment deferred; or
- deployed artifact.

Formal completion reports are reserved for major governed initiatives, significant reference implementations, and governed project or objective closure.

## 17. Standard Result Conditions

Use these standard result classes:

| Result class | Meaning |
|---|---|
| CLARIFICATION REQUIRED | More information is needed before the pipeline can continue. |
| GOVERNANCE DECISION REQUIRED | The request requires new or changed governance. |
| VALIDATION FAILED | Validator v1 or a required review check found a blocking issue. |
| INTEGRATION AUTHORIZATION REQUIRED | State-changing repository work is needed but not authorized. |
| INTEGRATION DECISION REQUIRED | A staging, commit, PR, merge, path, or conflict decision is required. |
| DEFERRED CAPABILITY REQUIRED | The request depends on an approved deferred capability. |
| STOPPED | The run stopped without a completed handoff. |

Do not create excessive bespoke failure states.

## 18. Lean State Model

Use this lean state model:

- INTAKE
- CLASSIFIED
- DRAFTED
- CONVERTED
- REVIEW_READY
- INTEGRATION_READY
- INTEGRATED
- COMPOSED
- CLOSED
- STOPPED

Gap resolution, Validator routing, and deployment status are usually recorded as evidence or substates instead of mandatory top-level states.

## 19. Automation Boundary

Automation may assist with:

- classification;
- question generation;
- drafting;
- Converter handoff;
- compatibility checks;
- Validator command preparation;
- evidence capture; and
- closeout text.

Automation must not:

- mutate the repository without explicit authorization;
- create governed IDs;
- create object types;
- create registries;
- modify Validator v1;
- initiate Validator v2;
- automate publication; or
- perform deployment without separate explicit authorization.

## 20. Stage-by-Stage Handoff Contract

| Stage | Input | Action | Output | Pass condition | Stop condition | Next stage |
|---|---|---|---|---|---|---|
| Intake | Idea or existing source | Capture purpose, source, and requested outcome. | Intake summary | Source is usable or limitations are clear. | Source cannot be accessed or represented honestly. | Classification |
| Classification | Intake summary | Select routing result and output shape. | Classification decision | Approved route exists. | Unsupported type or governance dependency. | Gap resolution or Draft |
| Gap resolution | Classification decision | Ask only material questions. | Resolved inputs or explicit limitations | Enough information exists to draft. | Blocking ambiguity remains. | Draft |
| Draft | Resolved inputs | Create or align substantive artifact content. | Draft artifact content | Meaning and responsibility boundary are preserved. | Unsupported claims or unresolved required content. | Converter |
| Converter | Draft content | Use Converter v3.0.0 handoff. | YAML Markdown candidate | Candidate is normalized and unresolved metadata is surfaced. | Metadata conflict or unsupported conversion request. | Repository-compatible gate |
| Repository-compatible gate | YAML Markdown candidate | Check structure and repository semantics. | Compatibility result | Candidate is suitable for validation and human review. | Invalid metadata, invented governance, or implausible route. | Validator routing or Human review |
| Validator routing | Explicit file | Run supported Validator v1 checks where applicable. | Validator evidence | No blocking supported failure or limitation recorded. | Blocking validation failure. | Human review or correction |
| Human review | Artifact and evidence | Review against the standard gate. | Review decision | READY FOR CONTROLLED INTEGRATION. | Changes or owner decision required. | Integration handoff |
| Integration handoff | Reviewed package | Prepare controlled repository operation plan. | Integration package | State-changing authorization exists or is requested. | Authorization missing. | Integration or STOPPED |
| Integration | Authorized package | Stage, commit, push, PR, merge, or sync when separately authorized. | Integrated artifact | Repository operation is verified. | Repository conflict or failed operation. | Composition or Closeout |
| AI System composition | Integrated artifacts | Represent dependencies through existing AI System mechanisms when needed. | Composition evidence | Dependencies are represented or honestly deferred. | ID or system-governance decision required. | Deployment handoff or Closeout |
| Deployment handoff | Approved deployment request | Route to platform-specific deployment process. | Deployment state | Deployment confirmed or deferred. | Deployment not authorized or unavailable. | Closeout |
| Closeout | Final evidence | Record outcome and limitations. | Final status or report | Result and next action are clear. | Missing evidence. | Done |

## 21. Deferred Capabilities

The pipeline does not implement:

- new metadata standards;
- new object types;
- new registries;
- Validator v2;
- Validator v1 changes;
- namespace governance;
- relationship registries;
- ID allocation;
- publication automation;
- CI expansion;
- repository-wide migration;
- mass artifact conversion;
- AIS 4B;
- unrelated template redesign;
- production GPT deployment;
- browser automation; or
- workflow-engine software.
