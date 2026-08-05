---
title: AI Systems
id:
object_type: index
status: draft
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/ai-systems/README.md
relationships:
  references:
    - ARC-MET-001
    - ARC-REL-001
    - ARC-ADP-001
---

# AI Systems

## Purpose

The `docs/ai-systems/` family contains governed, platform-independent AI System Specifications and their domain navigation. A specification defines a managed AI system's authoritative behavior, responsibilities, controls, dependencies, limitations, and implementation contract.

## Family Authority

The [AI System Specification Standard](ai-system-specification-standard.md) governs this artifact family. It extends the universal metadata contract in `ARC-MET-001`, uses relationship semantics governed by `ARC-REL-001`, and follows platform-adapter architecture governed by `ARC-ADP-001`.

## Artifact Boundaries

- AI System Specifications define authoritative system behavior and responsibilities.
- Knowledge files provide durable domain knowledge but do not redefine system governance.
- Behavior files provide reusable task, role, or workflow behavior but do not override specifications.
- Platform adapters implement specifications for particular platforms but do not replace them or weaken their controls.

## Canonical Routing

Domain-specific specifications use:

```text
docs/ai-systems/<domain>/<system-name>-ai-system-specification-v<version>.md
```

A domain index at `docs/ai-systems/<domain>/README.md` is required when canonical domain specifications are introduced.

## Current Domain Areas

### Career Development

Career Development is the first intended pilot domain. Its current AI System Specification draft remains noncanonical until the family-governance package and pilot-alignment package are reviewed and approved. This index does not present or link that draft as a canonical specification.

## Navigation

- [AI System Specification Standard](ai-system-specification-standard.md)
