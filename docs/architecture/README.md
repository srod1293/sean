---
title: Repository Architecture Guide
id: ARC-INDEX-001
object_type: index
status: draft
owner: Repository Architecture
version: "2.0.0"
canonical_path: docs/architecture/README.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
    - ARC-MET-001
    - ARC-REL-001
    - ARC-REP-001
    - ARC-RET-001
    - ARC-ADP-001
    - ARC-GOV-001
---

# Repository Architecture Guide

## Purpose

This guide is the canonical entry point for the repository architecture.

It explains:

- what the architecture documents define
- how the documents work together
- the recommended reading order
- where each architecture standard is located
- how contributors should use the architecture set
- how humans and AI systems should navigate the architecture
- how the architecture should be maintained over time

The architecture set provides a lightweight but structured foundation for managing repository knowledge as reusable, governed, traceable, and platform-independent Knowledge Objects.

---

## Architecture Objectives

The architecture is intended to help the repository:

- maintain clear canonical sources
- organize knowledge consistently
- support efficient human and AI retrieval
- preserve source traceability
- reduce duplication
- manage lifecycle status
- support future platform integrations
- remain easy to maintain
- scale without unnecessary complexity

The architecture should guide repository behavior without turning ordinary Markdown contribution into an overly complex process.

---

## Architecture Document Set

The architecture consists of eight primary standards and this guide.

| Order | Document | Stable ID | Purpose |
|---:|---|---|---|
| 1 | [Platform Vision](01-platform-vision.md) | `ARC-VIS-001` | Defines the long-term purpose, principles, and intended direction of the repository platform. |
| 2 | [Knowledge Object Model](02-knowledge-object-model.md) | `ARC-KOM-001` | Defines what constitutes a Knowledge Object and how repository knowledge should be structured. |
| 3 | [Metadata Standard](03-metadata-standard.md) | `ARC-MET-001` | Version 2.0.0 defines canonical metadata, controlled values, family extensions, compatibility rules, and validation layers for managed artifacts. |
| 4 | [Relationship Model](04-relationship-model.md) | `ARC-REL-001` | Defines how Knowledge Objects reference, govern, implement, extend, support, and supersede one another. |
| 5 | [Repository Standards](05-repository-standards.md) | `ARC-REP-001` | Defines repository-wide rules for structure, naming, Markdown, Git, AI contributions, and maintenance. |
| 6 | [Retrieval Strategy](06-retrieval-strategy.md) | `ARC-RET-001` | Defines how humans, AI systems, and search tools should locate and use repository knowledge. |
| 7 | [Platform Adapter Model](07-platform-adapter-model.md) | `ARC-ADP-001` | Defines how canonical repository content may be transformed for use in external platforms. |
| 8 | [Governance Model](08-governance-model.md) | `ARC-GOV-001` | Defines ownership, review, lifecycle, approval, maintenance, supersession, and archival. |
| 9 | Repository Architecture Guide | `ARC-INDEX-001` | Provides the canonical index and navigation entry point for the architecture set. |

---

## Recommended Reading Order

For a complete understanding of the repository architecture, read the documents in numerical order.

### 1. Platform Vision

Start with:

```text
01-platform-vision.md
```

This document explains why the repository exists as a knowledge platform and establishes the guiding direction for the architecture.

It should be used to evaluate whether future repository changes remain aligned with the intended vision.

---

### 2. Knowledge Object Model

Continue with:

```text
02-knowledge-object-model.md
```

This document defines the fundamental unit of managed knowledge in the repository.

It explains how documents, prompts, templates, guides, frameworks, source notes, and other maintained assets may be treated as Knowledge Objects.

---

### 3. Metadata Standard

Continue with:

```text
03-metadata-standard.md
```

This document defines how Knowledge Objects identify themselves and communicate their:

- stable identity
- title
- type
- lifecycle status
- ownership
- version
- canonical path
- relationships

Version 2.0.0 retains `03-metadata-standard.md` and `ARC-MET-001` as the sole canonical metadata authority while introducing controlled migration compatibility for legacy metadata.

---

### 4. Relationship Model

Continue with:

```text
04-relationship-model.md
```

This document defines how Knowledge Objects connect.

It provides the canonical relationship vocabulary for:

- references
- governs
- implements
- extends
- derived_from
- supports
- related_to
- supersedes
- superseded_by

---

### 5. Repository Standards

Continue with:

```text
05-repository-standards.md
```

This document serves as the operational standard for repository behavior.

It defines expectations for:

- directory organization
- file naming
- Markdown structure
- metadata
- relationships
- Git usage
- commits
- AI-assisted contributions
- validation
- maintenance

---

### 6. Retrieval Strategy

Continue with:

```text
06-retrieval-strategy.md
```

This document defines how relevant repository knowledge should be located and selected.

It emphasizes:

- canonical-first retrieval
- lifecycle awareness
- section-level retrieval
- source grounding
- context efficiency
- relationship-aware expansion
- retrieval before generation

---

### 7. Platform Adapter Model

Continue with:

```text
07-platform-adapter-model.md
```

This document defines how repository knowledge may be transformed or packaged for:

- AI projects
- external knowledge platforms
- retrieval systems
- vector databases
- websites
- APIs
- document platforms
- automation workflows

The canonical repository remains the source of truth.

---

### 8. Governance Model

Finish with:

```text
08-governance-model.md
```

This document defines how Knowledge Objects become trusted, maintained, changed, superseded, archived, or deleted.

It establishes the repository’s governance expectations for:

- ownership
- lifecycle
- review
- approval
- significant changes
- AI-assisted contributions
- automation
- conflict resolution
- archival

---

## How the Documents Work Together

The architecture documents form a connected system.

```text
Platform Vision
      ↓
Knowledge Object Model
      ↓
Metadata Standard
      ↓
Relationship Model
      ↓
Repository Standards
      ↓
Retrieval Strategy
      ↓
Platform Adapter Model
      ↓
Governance Model
```

The sequence represents a progression from intent to operation.

### Platform Vision

Defines why the platform exists.

### Knowledge Object Model

Defines what the repository manages.

### Metadata Standard

Defines how managed objects identify and describe themselves.

### Relationship Model

Defines how objects connect.

### Repository Standards

Defines how repository content should be created and maintained.

### Retrieval Strategy

Defines how knowledge should be located and used.

### Platform Adapter Model

Defines how canonical knowledge may be delivered to external systems.

### Governance Model

Defines how the architecture and Knowledge Objects remain trustworthy over time.

---

## Architecture Dependency Map

The following table summarizes major dependencies.

| Document | Primary Dependencies |
|---|---|
| Platform Vision | None |
| Knowledge Object Model | Platform Vision |
| Metadata Standard | Platform Vision, Knowledge Object Model |
| Relationship Model | Knowledge Object Model, Metadata Standard |
| Repository Standards | Vision, Object Model, Metadata, Relationships |
| Retrieval Strategy | Object Model, Metadata, Relationships, Repository Standards |
| Platform Adapter Model | Retrieval Strategy and all earlier architecture standards |
| Governance Model | All prior architecture standards |
| Architecture Guide | All architecture documents |

A change to an earlier document may affect several later documents.

For example, changing required metadata may require review of:

- the Relationship Model
- Repository Standards
- Retrieval Strategy
- Platform Adapter Model
- Governance Model
- this guide

---

## Canonical Architecture Sources

The files in this directory are the canonical architecture sources:

```text
docs/architecture/
```

The canonical architecture files are:

```text
docs/architecture/01-platform-vision.md
docs/architecture/02-knowledge-object-model.md
docs/architecture/03-metadata-standard.md
docs/architecture/04-relationship-model.md
docs/architecture/05-repository-standards.md
docs/architecture/06-retrieval-strategy.md
docs/architecture/07-platform-adapter-model.md
docs/architecture/08-governance-model.md
docs/architecture/README.md
```

Copies, exports, summaries, generated indexes, and external platform representations should not replace these files as the authoritative source.

---

## Stable IDs

The architecture set uses stable IDs so objects can be referenced independently of file paths.

| Stable ID | Document |
|---|---|
| `ARC-VIS-001` | Platform Vision |
| `ARC-KOM-001` | Knowledge Object Model |
| `ARC-MET-001` | Metadata Standard |
| `ARC-REL-001` | Relationship Model |
| `ARC-REP-001` | Repository Standards |
| `ARC-RET-001` | Retrieval Strategy |
| `ARC-ADP-001` | Platform Adapter Model |
| `ARC-GOV-001` | Governance Model |
| `ARC-INDEX-001` | Repository Architecture Guide |

Stable IDs should not be reused for different objects.

File paths may change in the future, but stable IDs should remain consistent whenever the object’s identity remains the same.

---

## Lifecycle Status

The architecture documents currently use:

```yaml
status: draft
```

This indicates that the architecture has been created and committed but has not yet completed a formal architecture-wide review and approval process.

The architecture documents may later transition through:

```text
draft → review → approved → published
```

Individual documents should not be marked approved or published without reviewing the architecture set as a connected system.

---

## Current Governance Approach

At the current repository stage:

- the Repository Owner may also serve as Architecture Owner
- direct commits to `main` are acceptable
- each architecture document should be reviewed individually
- the full architecture set should be reviewed before approval
- AI-assisted drafts require human review
- validation should remain lightweight
- unrelated files should not be staged together
- generated files should remain separate from canonical content
- platform adapters should remain one-way by default

This model may become more formal if repository scale, contribution volume, or operational risk increases.

---

## Using the Architecture for Repository Decisions

When considering a repository change, use the architecture to answer the following questions.

### Vision

Does the change support the intended platform direction?

Reference:

```text
ARC-VIS-001
```

### Object Model

What type of Knowledge Object is being created or changed?

Reference:

```text
ARC-KOM-001
```

### Metadata

What metadata is required?

Reference:

```text
ARC-MET-001
```

### Relationships

How does the object connect to existing knowledge?

Reference:

```text
ARC-REL-001
```

### Repository Behavior

Where should the file live, how should it be named, and how should it be committed?

Reference:

```text
ARC-REP-001
```

### Retrieval

How will humans and AI systems find and use the object?

Reference:

```text
ARC-RET-001
```

### Platform Use

Does the object need to be transformed for another platform?

Reference:

```text
ARC-ADP-001
```

### Governance

Who owns the object, what is its lifecycle status, and what review is required?

Reference:

```text
ARC-GOV-001
```

---

## Using the Architecture with AI Systems

AI assistants should use this guide as the starting point when working with repository architecture.

An AI assistant should:

1. identify the relevant architecture object
2. retrieve the canonical document
3. inspect lifecycle status
4. retrieve the relevant sections
5. preserve repository terminology
6. follow documented relationships when necessary
7. distinguish architecture requirements from recommendations
8. avoid inventing missing repository rules
9. identify conflicts or gaps
10. treat AI-generated output as proposed content until reviewed

The complete architecture set should not be loaded automatically when only one or two documents are needed.

---

## Retrieval Guidance

For most architecture questions, begin with this guide and then retrieve the most relevant document.

Examples:

| Question | Primary Document |
|---|---|
| Why is the repository being designed this way? | Platform Vision |
| What counts as a Knowledge Object? | Knowledge Object Model |
| Which YAML fields are required? | Metadata Standard |
| How should objects connect? | Relationship Model |
| How should files be named or committed? | Repository Standards |
| How should AI retrieve repository content? | Retrieval Strategy |
| How should content be prepared for ChatGPT or Notion? | Platform Adapter Model |
| Who approves changes or archives content? | Governance Model |

Retrieve supporting documents only when the question requires broader context.

---

## Contribution Workflow

Use this workflow for additions and maintenance. The [Knowledge Development How-To](knowledge-development-and-documentation-integration-how-to.md) is the standalone handoff. The [refinement completion report](2026-12-03-repository-refinement-completion-report.md) records historical evidence and deferred work.

1. Receive the source material or development objective and identify any missing inputs.
2. Verify the current approved repository and family standards.
3. Confirm clean, synchronized `main`, then use a dedicated branch for the approved scope.
4. Classify the change as supporting documentation, a governed artifact, or executable work.
5. Search for existing coverage, related artifacts, and canonical sources.
6. Select the existing content family and template where applicable.
7. Draft the change and preserve source attribution and uncertainty.
8. Apply applicable metadata and governed relationships.
9. Update the nearest relevant navigation entry.
10. Review source fidelity, quality, disclosure, and confidentiality.
11. Run the applicable checks in the matrix below.
12. Report the diff and exact integration allowlist.
13. Obtain human approval for the proposed scope before staging.
14. Stage explicit paths and verify the full staged diff and exact path set.
15. Commit the approved scope and verify the resulting commit.
16. Obtain authorization for remote publication.
17. Publish the approved branch through a GitHub pull request. Verify the head, base, file scope, and required checks and approvals before merging.
18. After integration, fast-forward local `main`, verify synchronization, and confirm a clean worktree and index.

---

## Recommended Git Sequence

Before starting a contribution, check that the workspace is clean. Then synchronize `main` before creating a work branch. If synchronization needs a non-fast-forward operation, report the divergence for review.

```powershell
git status
git switch main
git fetch origin
git pull --ff-only origin main
git rev-list --left-right --count origin/main...HEAD
```

After scope approval, stage only the literal paths from the allowlist using `git add --` followed by those paths. Verify the staged scope and content before committing.

```powershell
git diff --cached --check
git diff --cached --name-only
git diff --cached
```

Commit:

```powershell
git commit -m "docs: describe the architecture change"
```

Verify the local commit before requesting publication. Upon authorization, push only the approved work branch. Use the pull request checks and repository protections to govern the merge. After the merge, repeat the clean-state synchronization above and verify that local and remote `main` agree.

```powershell
git log -1 --oneline
git show --stat HEAD
git status
```

## Risk-Based Validation Matrix

Apply the relevant rows and all governing family requirements. Ordinary Markdown changes use targeted documentation checks. When the scope spans multiple rows, run the applicable checks for each.

| Change type | Minimum validation |
| --- | --- |
| Ordinary supporting Markdown | Source fidelity, formatting, placement, relative links and path casing, disclosure, and change scope. |
| Governed knowledge artifact | Applicable metadata, controlled values, identifiers, relationships, and lifecycle. |
| Behavioral or instruction artifact | Applicable metadata, instruction consistency, boundaries, and version alignment. |
| AI System specification | Package governance, version authority, artifact references, and applicable schema and identity checks. |
| AI System release candidate | Structural validation and comparative runtime evaluation before promotion. |
| Governance or registry change | YAML parsing, duplicate-key detection, schema validation, and relevant regression tests. |
| Validator implementation change | Full applicable Validator suite and focused regression coverage. |
| Career Log Wrapper change | Applicable isolated automated tests using synthetic fixtures and credentials, with outbound network and subprocess launches blocked. |
| Dependency change | Dependency integrity, compatibility, and affected regression tests. |
| Architecture change | Targeted impact assessment and applicable governance validation. |

Use the existing [Repository Validator](../../tools/repository-validator/README.md) and [Career Log Wrapper](../../tools/career-log-wrapper/README.md) instructions for applicable runs. Record outcomes as **Passed**, **Failed**, **Expected rejection**, **Warning**, **Not performed**, or **Blocked**. Record scope, evidence, and limitations. Historical results belong to the revision and execution that produced them.

---

## Architecture Change Review

Before changing an architecture standard, determine whether the change is:

- editorial
- additive
- behavioral
- breaking

Editorial changes may have limited impact.

Behavioral or breaking changes may require review across the architecture set.

Examples of high-impact changes include:

- changing required metadata
- renaming a stable relationship
- changing lifecycle definitions
- changing canonical source rules
- changing repository structure
- changing platform synchronization direction
- changing approval authority

---

## Maintenance Responsibilities

The Architecture Owner should periodically review:

- internal consistency
- broken links
- duplicate requirements
- outdated examples
- invalid relationships
- missing definitions
- lifecycle alignment
- platform compatibility
- retrieval effectiveness
- governance relevance

The architecture should evolve deliberately rather than through uncoordinated edits.

---

## Generated and Supporting Files

Generated indexes and historical review packages may support architecture work.

- `repository-index.txt`
- `repository-tree.txt`
- [Phase 2 repository README package](phase-2-repository-readmes.md)
- [Phase 3 knowledge architecture review package](phase-3-knowledge-architecture-review.md)
- [Phase 4 metadata and lifecycle review package](phase-4-metadata-lifecycle-review.md)

These files are not automatically canonical architecture standards.

Before committing them, determine:

- their purpose
- whether they are source material, planning documents, or generated artifacts
- whether they should be retained
- where they should live
- whether they require metadata
- whether they duplicate canonical content
- whether they should remain untracked

---

## Historical Phase 4 records

- [Repository implementation decision log](phase-4-repository-implementation-decision-log.md)
- [Workstream 1 metadata governance closeout](phase-4-workstream-1-closeout-report.md)
- [Workstream 2 AI System specification closeout](phase-4-workstream-2-closeout-report.md)
- [Workstream 3 Validator v1 completion report](phase-4-workstream-3-validator-v1-completion-report.md)

---

## Architecture Completion Criteria

The initial architecture phase is complete when:

1. all eight primary architecture documents exist
2. each document has valid metadata
3. each document has a stable ID
4. all documents are committed and pushed
5. this guide links to all architecture documents
6. the architecture set has been reviewed for consistency
7. lifecycle status has been deliberately confirmed
8. unrelated planning or generated files have been reviewed
9. the repository has a clean and understandable architecture entry point

Completion of the files does not automatically mean the architecture is approved.

Approval should follow a connected architecture review.

---

## Next Recommended Review

After this guide is committed, the next recommended activity is an architecture-wide review covering:

- document consistency
- metadata alignment
- relationship integrity
- naming consistency
- lifecycle status
- duplicate requirements
- missing guidance
- repository implementation readiness

Assess the purpose and content of the [historical review packages](#generated-and-supporting-files) before using them in the review.

---

## Summary

The Repository Architecture Guide provides the canonical entry point for the repository architecture.

The architecture set defines:

- why the repository platform exists
- what Knowledge Objects are
- how they are described
- how they relate
- how the repository operates
- how knowledge is retrieved
- how external platforms consume canonical content
- how knowledge is governed

The architecture should remain:

- clear
- lightweight
- canonical-first
- metadata-aware
- relationship-aware
- retrieval-efficient
- platform-independent
- governed
- maintainable

Use this guide to locate the correct architecture source before making repository-wide decisions.
