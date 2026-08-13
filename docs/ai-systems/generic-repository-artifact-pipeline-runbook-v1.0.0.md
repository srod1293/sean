---
title: Generic Repository Artifact Pipeline Runbook
id:
object_type: framework
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/ai-systems/generic-repository-artifact-pipeline-runbook-v1.0.0.md
---

# Generic Repository Artifact Pipeline Runbook

## 1. Purpose

This runbook provides a reusable operator procedure for executing the Generic Repository Artifact Pipeline.

Use it with the Pipeline Specification at `docs/ai-systems/generic-repository-artifact-pipeline-specification-v1.0.0.md`.

This runbook is procedural. It does not redefine `ARC-MET-001`, the AI Artifact Framework, Converter v3.0.0, or Validator v1.

## 2. Authorization Boundary

Separate work into two categories:

| Category | Allowed without state-changing authorization | Requires separate authorization |
|---|---|---|
| Read-only / drafting work | source review, classification, questions, drafting, compatibility review, human review preparation | none |
| State-changing repository work | none | branch creation, file creation, staging, commit, push, PR, merge, rebase, reset, stash, publication, deployment |

Never stage, commit, push, create a PR, merge, rebase, reset, stash, publish, or deploy unless the current task explicitly authorizes that operation.

## 3. Repository Checkpoint Verification

When repository work is involved, verify:

1. working directory;
2. current branch;
3. HEAD;
4. upstream;
5. ahead/behind parity;
6. expected tracked, modified, and untracked files;
7. protected draft hashes if named by the task; and
8. stash status if named by the task.

If repository state creates material ambiguity, stop and report the blocker.

## 4. Intake Capture

Record:

- pipeline mode;
- source;
- requested outcome;
- domain;
- intended audience or AI system;
- known constraints;
- requested output shape; and
- authorization boundary.

## 5. Entry-Mode Selection

Choose one entry mode:

| Mode | Select when |
|---|---|
| Idea Mode | The user provides a concept or need but not a mature source artifact. |
| Existing Source Mode | The user provides source material to transform into an artifact. |
| Alignment Mode | The user provides an existing artifact or reference implementation to normalize or trace. |

Then choose output shape:

- Single Artifact.
- Paired Knowledge + Behavioral Artifacts.

Do not treat output shape as a governance mode.

## 6. Artifact Classification

Classify by responsibility:

| Classification | Use when | Metadata posture |
|---|---|---|
| Knowledge File | Content records what is true, known, durable, contextual, or referenceable. | `object_type: reference` |
| Behavioral File | Content records what to do, how to execute, roles, workflows, or controls. | `object_type: prompt` |
| Knowledge + Behavioral pair | Source contains both durable knowledge and reusable execution behavior. | `reference` plus `prompt` |
| Other governed artifact | Source maps to an existing approved artifact type. | Existing object type only |
| Clarification required | Classification is materially ambiguous. | Ask targeted questions |
| Governance decision required | The request needs new governance. | Stop |

Do not invent artifact types.

## 7. Targeted Gap Questions

Ask questions only when needed to continue.

Potential questions:

- What is the artifact's purpose?
- What domain should own it?
- What source or provenance supports it?
- Which AI system should use it?
- Who is the audience?
- Is this Knowledge, Behavior, or both?
- What output is required?
- What constraints apply?
- What dependencies are known?
- What repository path is expected?
- Which governed metadata remains unresolved?

If existing information is sufficient, record `Gap interview: not required`.

## 8. Drafting

Draft or align the artifact content.

Ensure the draft:

- preserves source meaning;
- separates Knowledge and Behavior when needed;
- avoids unsupported claims;
- avoids invented IDs, relationships, object types, and lifecycle values;
- records unresolved questions; and
- is ready for Converter v3.0.0 handoff.

## 9. Converter v3.0.0 Handoff

Default mode: Clean Convert.

Provide the converter handoff with:

- draft content;
- classification;
- known metadata;
- unresolved metadata;
- conversion mode; and
- intended repository path if known.

Expected output:

- YAML Markdown;
- normalized headings and body;
- repository-compatible candidate;
- explicit unresolved governed metadata.

Do not modify Converter v3.0.0.

## 10. Repository-Compatible Checks

Before human review, check:

- YAML front matter exists and is valid;
- canonical repository core is present where required;
- `object_type` is approved;
- lifecycle/status values are governed;
- identity is not invented;
- relationships are not invented;
- repository routing is plausible; and
- limitations are explicit.

Use `repository-compatible` only for this readiness state. Use `repository-validated` only when applicable repository-aware validation has actually succeeded.

## 11. Validator v1 Routing

Run Validator v1 only when an explicit file exists and validation is applicable.

Record:

- file checked;
- command;
- result;
- errors;
- warnings;
- unsupported checks; and
- correction route.

Validator v1 does not provide Knowledge-specific validation, Behavioral-specific validation, relationship validation, namespace allocation, historical ID ledger validation, publication eligibility, or Validator v2 behavior.

## 12. Human-Review Preparation

Prepare the artifact package for one standard gate:

```text
READY FOR CONTROLLED INTEGRATION
```

Review for:

- source fidelity;
- Knowledge/Behavior boundary;
- metadata correctness;
- no invented governance;
- Validator evidence or limitation;
- repository routing;
- dependency semantics;
- content quality; and
- maintainability.

## 13. Packaging and Routing

Use existing repository conventions:

- `docs/<domain>/knowledge/`
- `docs/<domain>/behavior/`
- `docs/ai-systems/<domain>/`

Other artifact types use already approved repository locations.

Do not create broad new artifact directories.

## 14. Controlled-Integration Handoff

If human review passes and repository integration is needed, prepare:

- exact files;
- exact paths;
- staged-diff review expectation;
- suggested commit grouping;
- push/PR boundary;
- merge/post-merge verification needs; and
- required authorization.

Stop at `INTEGRATION AUTHORIZATION REQUIRED` unless the current task authorizes the state-changing operation.

## 15. AI System Composition

When needed, compose through existing AI System Specification concepts:

- `knowledge_dependencies`;
- `behavior_dependencies`.

If stable IDs are unresolved, omit governed dependency metadata where required and document the composition conceptually.

## 16. Optional Deployment Handoff

Production deployment is optional and downstream.

If requested, record:

- target platform;
- required artifacts;
- authorization state;
- deployment limitations; and
- next action.

Do not perform deployment or browser automation without separate explicit authorization.

## 17. Final State and Result

End with one of these states:

- REVIEW_READY
- INTEGRATION_READY
- INTEGRATED
- COMPOSED
- CLOSED
- STOPPED

Use standard result classes:

- CLARIFICATION REQUIRED
- GOVERNANCE DECISION REQUIRED
- VALIDATION FAILED
- INTEGRATION AUTHORIZATION REQUIRED
- INTEGRATION DECISION REQUIRED
- DEFERRED CAPABILITY REQUIRED
- STOPPED

## 18. Compact Execution Record

Use this record at the end of a run:

```text
Pipeline mode:
Source:
Domain:
Classification:
Output shape:
Artifact outputs:
Unresolved metadata:
Converter mode/result:
Repository-compatible result:
Validator result/limitations:
Human review state:
Repository path(s):
Integration state:
Composition state:
Deployment state:
Final status:
Next action:
```

## 19. Stop Rules

Stop if the run requires:

- new governance;
- new object type;
- new registry;
- Validator modification;
- Validator v2;
- mandatory ID allocation;
- relationship validation;
- new repository hierarchy;
- domain redesign;
- publication or deployment automation; or
- files outside the authorized boundary.
