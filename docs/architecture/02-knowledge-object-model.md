---
title: Knowledge Object Model
id: ARC-KOM-001
object_type: standard
status: draft
owner: Repository Architecture
version: "2.1.0"
canonical_path: docs/architecture/02-knowledge-object-model.md
relationships:
  references:
    - ARC-VIS-001
---

# Knowledge Object Model

## Purpose

The Knowledge Object Model defines the canonical structure for reusable knowledge within this repository.

Its purpose is to establish a lightweight, consistent way to organize knowledge while remaining flexible enough to support future growth without introducing unnecessary complexity.

This document intentionally defines only the concepts required for long-term maintainability. Implementation details such as metadata fields and formatting standards are defined separately within the Metadata Standard.

---

## Design Principles

The Knowledge Object Model follows five guiding principles.

### 1. Simplicity First

The repository should remain easy to understand and easy to contribute to.

Avoid creating object types, metadata, or relationships unless they provide clear long-term value.

### 2. Knowledge Is Modular

Each knowledge object should represent a single reusable concept.

Objects should be independently understandable whenever practical.

### 3. Stable Identity

Knowledge objects should maintain a stable identity even if:

- titles change
- locations change
- content evolves

Stable identifiers support reliable cross-references and future automation.

### 4. Progressive Standardization

Existing repository content is not required to immediately adopt this model.

The standard is applied to:

- new knowledge objects
- significantly revised knowledge objects
- architectural documents

Migration should occur gradually over time.

### 5. Flexibility Over Completeness

The model intentionally favors a small number of object types and minimal required metadata.

New object types should only be introduced when they represent genuinely different kinds of reusable knowledge.

---

## Knowledge Object

A Knowledge Object is a reusable Markdown document that represents a distinct unit of knowledge within the repository.

A Knowledge Object may contain:

- documentation
- reference material
- reusable prompts
- templates
- frameworks
- learning records
- architectural guidance
- source notes

Supporting repository files that exist only for navigation or repository maintenance are not required to become Knowledge Objects.

---

## Canonical Object Types

The Metadata Standard (`ARC-MET-001`) governs the permanent controlled values for `object_type`. This model describes their conceptual roles but does not create aliases or independent controlled values.

| Object Type | Purpose |
|---|---|
| `architecture` | Repository architecture and foundational design decisions |
| `standard` | Defines required conventions or rules |
| `framework` | Organizes concepts into a reusable model |
| `guide` | Explains how to perform a process or activity |
| `template` | Reusable starting point for creating new content |
| `prompt` | Reusable AI prompt or instruction set |
| `source-note` | Captures distilled knowledge from an external source |
| `learning-record` | Documents a learning event or lesson |
| `applied-learning-record` | Documents confirmed application of learning |
| `reference` | Long-term reference material |
| `index` | Navigation and discovery document |
| `ai-system-specification` | A platform-independent specification defining an AI system's authoritative behavior, responsibilities, controls, dependencies, limitations, and implementation contract |

Additional object types may be introduced only through the extension governance defined by `ARC-MET-001`. Legacy values are migration inputs rather than permanent aliases.

The AI System Specification family standard extends the universal metadata contract for that family. It does not duplicate or replace the permanent registry authority of `ARC-MET-001`.

---

## Object Identity

Knowledge Objects may be assigned stable identifiers.

Identifiers should:

- remain permanent
- never be reused
- remain unchanged if a document moves
- support reliable cross-references

Identifier conventions are defined within the Metadata Standard.

---

## Relationships

Knowledge Objects may reference other Knowledge Objects.

Relationships should remain intentionally lightweight.

Examples include:

- `references`
- `derived_from`
- `supersedes`
- `related_to`

Relationships are optional unless required by another standard.

---

## Repository Scope

Not every Markdown file is required to become a Knowledge Object.

Examples of supporting repository content include:

- README files
- temporary notes
- redirects
- utility documentation
- generated files

These may remain lightweight without requiring full metadata.

---

## Lifecycle

Knowledge Objects generally progress through the following lifecycle:

```text
Draft
  ↓
Review
  ↓
Approved
  ↓
Published
  ↓
Archived
```

---

## Revision History

| Version | Status | Summary |
|---|---|---|
| `"2.0.0"` | `draft` | Established the coordinated canonical Knowledge Object model and delegated permanent metadata registries to ARC-MET-001. |
| `"2.1.0"` | `draft` | Added the AI System Specification family to the descriptive object model while preserving ARC-MET-001 as registry authority. |
