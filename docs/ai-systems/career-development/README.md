---
title: Career Development AI Systems
id:
object_type: index
status: draft
owner: Repository Architecture
version: "1.0.0"
domain: career-development
canonical_path: docs/ai-systems/career-development/README.md
relationships:
  references:
    - ARC-MET-001
    - ARC-REL-001
    - ARC-ADP-001
    - AIS-CAREER-001
---

# Career Development AI Systems

## 1. Purpose

This index provides governed navigation for AI System Specifications in the `career-development` domain.

## 2. Scope

This domain area contains platform-independent AI System Specifications and navigation. Career Development knowledge, behavior, training, applied-learning, and source-note artifacts remain in their separate managed families and domain locations.

## 3. Governing Authorities

The [AI System Specification Standard](../ai-system-specification-standard.md) governs this family. The Metadata Standard (`ARC-MET-001`) remains the universal metadata and object-type authority, the Relationship Model (`ARC-REL-001`) governs relationship semantics, and the Platform Adapter Model (`ARC-ADP-001`) governs adapter architecture.

## 4. Domain Token

`CAREER` is the approved AIS domain token for `career-development`.

## 5. Managed AI Systems

The first managed pilot is the Career Development AI System, identified by `AIS-CAREER-001`.

## 6. Career Development AI System Specification

The [Career Development AI System Specification](career-development-ai-system-specification-v1.0.0.md) defines authoritative system-level behavior, responsibilities, controls, limitations, and implementation requirements. Its current lifecycle status is `review`; it is not yet published.

## 7. Relationship to Career Development Knowledge and Behavior

Career Development knowledge files provide durable domain context but may not redefine system governance. Behavior files provide reusable task, role, and workflow behavior but may not override the specification. These artifacts remain separate managed families, and this index does not assign identifiers to them.

## 8. Platform Implementations

Platform-specific implementations must conform to the specification. Current wrappers, settings, instructions, actions, and other platform mechanisms are not claimed as governed platform adapters unless they receive approved managed-artifact IDs.

## 9. Lifecycle and Publication State

The pilot specification is in `review`. Review does not constitute approval or publication, and the system must not be described as production solely from its document lifecycle.

## 10. Navigation

- [AI Systems family index](../README.md)
- [AI System Specification Standard](../ai-system-specification-standard.md)
- [Career Development AI System Specification](career-development-ai-system-specification-v1.0.0.md)
- [Career Development domain documentation](../../career-development/README.md)

## 11. Draft Status and ID Resolution

`docs/ai-systems/career-development/README.md` is itself a noncanonical Workstream 2 draft. Its blank `id:` is temporarily permitted under the draft exception and must be resolved through an approved index-ID assignment before this index becomes canonical, approved, or published.

## 12. Revision History

| Version | Status | Summary |
|---|---|---|
| `"1.0.0"` | `draft` | Initial Career Development AI Systems domain index supporting the first governed pilot |
