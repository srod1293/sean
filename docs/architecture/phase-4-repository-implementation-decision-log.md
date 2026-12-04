---
title: Phase 4 Repository Implementation Decision Log
id:
object_type: reference
status: review
version: "1.0.0"
---

# Phase 4 Repository Implementation Decision Log

## 1. Purpose

This document records approved governance decisions and implementation constraints for the coordinated major revision of `ARC-MET-001`.

This implementation decision log does not replace any canonical architecture document. It is a noncanonical planning artifact that governs Phase 4 implementation work only.

## 2. Scope

This document is limited to:

- Phase 4 repository implementation;
- Workstream 1 canonical architecture revision; and
- dependent validator, template, pilot, migration, and release workstreams.

## 3. Canonical Authority

- Current canonical metadata authority: `docs/architecture/03-metadata-standard.md`
- Canonical ID: `ARC-MET-001`
- The untracked file `docs/architecture/repository-metadata-standard.md` is migration input only and must not become a second canonical authority.

## 4. Approved Governance Decisions

### Decision 1 — Canonical Core Field Order

Target order:

1. `title`
2. `id`
3. `object_type`
4. `status`

Migration policy:

- controlled compatibility period;
- new and materially revised artifacts use the target order;
- legacy order remains temporarily valid;
- validators warn rather than fail during transition; and
- architecture artifacts migrate in a coordinated wave.

### Decision 2 — Relationship Representation

Controlled dual model during migration:

- existing architecture documents may retain nested relationships;
- approved flat relationship fields may be introduced for new or revised artifact families;
- validators support both during transition; and
- no automatic flat-only migration.

### Decision 3 — Architecture-Family Metadata Extension

Universal core:

- `title`
- `id`
- `object_type`
- `status`

Architecture-family required metadata:

- `owner`
- `version`
- `canonical_path`

These remain family requirements rather than universal core fields.

### Decision 4 — Canonical Object-Type Registry

- one permanent canonical object type per classification;
- no permanent transitional alias registry;
- legacy values must migrate to canonical replacements;
- compatibility handling is temporary implementation behavior only; and
- new artifacts may use canonical values only.

### Decision 5 — Universal Lifecycle

Approved lifecycle:

- `draft`
- `review`
- `approved`
- `published`
- `archived`

Domain-specific values such as:

- `needs-review`
- `completed`
- `applied`

must be migrated or represented through separately approved non-lifecycle metadata.

Do not invent that replacement field during Workstream 1.

### Decision 6 — Standards-First Semantic Versioning

Require quoted three-part semantic versions for:

- repository standards;
- architecture documents;
- AI System Specifications;
- validators; and
- governed templates.

Other artifact families migrate when materially revised.

### Decision 7 — Controlled Incomplete-Value Policy

- omit unsupported optional fields;
- blank required fields are allowed only in approved noncanonical drafts;
- `unknown` is permitted only for explicitly approved fields;
- templates may contain clearly marked placeholders;
- generated artifacts must remove unused placeholders; and
- published artifacts may not contain unresolved mandatory metadata without an approved exception.

### Decision 8 — Managed Artifact Families

The Repository Metadata Standard applies only to explicitly governed artifact families.

Initial managed families may include:

- repository and architecture standards;
- AI System Specifications;
- knowledge files;
- behavior specifications;
- learning records;
- applied-learning records;
- source notes;
- governed templates; and
- managed indexes.

Other Markdown remains supporting documentation unless deliberately promoted.

### Decision 9 — Coordinated Major Release

- revise `ARC-MET-001` through one coordinated major governance release;
- implementation may occur in controlled waves;
- do not publish competing standards; and
- validators, templates, migration guidance, compatibility policy, relationships, and navigation must support the same target release.

## 5. Implementation Constraints

- Governance decisions are frozen for Phase 4 unless a genuine contradiction blocks implementation.
- Do not create a second metadata authority.
- Do not assign unapproved IDs or namespaces.
- Do not stage or publish partial canonical revisions.
- Preserve the current recovery stash until restoration and implementation are independently verified.
- Keep the two restored drafts noncanonical and untracked until their dispositions are approved.
- Every workstream requires a validation gate.
- Implementation changes must remain recoverable.

## 6. Workstream Sequence

1. Canonical Architecture Revision
2. Artifact Family Standards
3. Validator Modernization
4. Template Modernization
5. Pilot Migration
6. Repository Migration
7. Coordinated Repository Release

## 7. Workstream 1 Completion Criteria

Workstream 1 is complete only when:

- `ARC-MET-001` remains the sole canonical metadata authority;
- the revised standard incorporates all approved governance decisions;
- its identity remains `ARC-MET-001`;
- architecture-family requirements are preserved;
- compatibility behavior is explicit;
- controlled values are internally consistent;
- affected architecture references are updated;
- no contradictory metadata authority remains;
- architecture validation passes; and
- the complete package is reviewed before staging.

## 8. Deferred Implementation Questions

The following implementation questions remain after governance:

- What are the exact canonical replacement mappings for legacy object types?
- How will the meaning of Career Development `applied` be preserved outside lifecycle status?
- What are the exact duration and exit criteria for compatibility modes?
- What are the final AI System Specification location and ID namespace?
- What are the exact validator rollout mechanics?

These are implementation questions and must not silently reopen the nine governance decisions.

## 9. Recovery State

- Branch: `test/career-development-v2.2-raw-source`
- Recovery stash: `stash@{0}`
- Stash message: `WIP: repository metadata standard and career development AI system specification v1.0.0 drafts — migration planning required`

Preserved draft hashes:

- `docs/architecture/repository-metadata-standard.md`
  - SHA-256: `13B328A7F4EC8BA8694E9C0B62A11FE78EF2B46A3EB2C1611EDEDE873FC124E2`
- `docs/ai-systems/career-development/career-development-ai-system-specification-v1.0.0.md`
  - SHA-256: `12DCA48AE47FA5B1743A6B18F7B14E6912271063ACDA031C255C37DD5214D1CD`

## 10. Revision History

| Version | Status | Summary |
|---|---|---|
| `"1.0.0"` | `review` | Initial Phase 4 implementation decision log recording the nine approved repository metadata governance decisions |
