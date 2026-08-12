---
title: Repository Standards
id: ARC-REP-001
object_type: standard
status: draft
owner: Repository Architecture
version: "1.1.0"
canonical_path: docs/architecture/05-repository-standards.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
    - ARC-MET-001
    - ARC-REL-001
  governs:
    - ARC-RET-001
    - ARC-ADP-001
    - ARC-GOV-001
---

# Repository Standards

## Purpose

The Repository Standards define how knowledge should be created, organized, named, maintained, reviewed, and published within the AI Knowledge Repository.

This document serves as the operational constitution for the repository.

It provides consistent rules for human contributors, AI assistants, automation tools, and future platform integrations while preserving the repository’s intended qualities:

- lightweight
- flexible
- understandable
- maintainable
- retrieval-friendly
- platform-independent
- progressively governable

The goal is not to impose unnecessary process.

The goal is to ensure that high-value knowledge remains reliable, discoverable, reusable, and manageable as the repository grows.

---

## Scope

These standards apply to:

- managed Knowledge Objects
- canonical architecture documents
- reusable prompts
- frameworks
- guides
- templates
- source notes
- learning records
- indexes
- supporting repository documentation
- AI-generated repository contributions

Temporary working files and generated analysis artifacts may follow lighter requirements until they are promoted into maintained repository content.

---

## Governing Principles

### 1. Markdown Is the Canonical Format

Markdown is the preferred canonical format for repository knowledge.

Markdown should be:

- readable without specialized software
- compatible with Git
- portable across AI platforms
- easy to review through diffs
- structured with meaningful headings
- free from unnecessary formatting complexity

Platform-specific representations may be generated from Markdown, but they should not silently replace canonical repository content.

---

### 2. Git Is the Change Record

Git provides the authoritative history of repository changes.

Every maintained contribution should be:

- reviewable
- attributable
- committed with a meaningful message
- limited to an understandable scope
- pushed to the appropriate remote branch

Do not use commit history as a substitute for clear document lifecycle metadata.

---

### 3. Human and AI Contributions Follow the Same Standards

Content created by an AI assistant must meet the same quality and structural expectations as content written by a person.

AI-generated content must not be treated as authoritative merely because it is complete or well formatted.

Before publication, contributors should review:

- accuracy
- relevance
- metadata
- relationships
- unsupported assumptions
- duplication
- operational usefulness

---

### 4. Structure Should Serve Retrieval and Maintenance

Repository structure should help both humans and AI systems determine:

- what an object is
- where it belongs
- whether it is authoritative
- how it relates to other objects
- whether it remains active
- how it should be used

Directory depth, metadata, naming, and linking should remain purposeful.

---

### 5. Governance Should Be Proportional

High-value canonical content requires stronger governance than temporary or supporting files.

Not every file requires:

- a stable ID
- extensive metadata
- formal approval
- version numbering
- complex relationships

Governance should increase with the object’s authority, reuse, operational impact, and expected lifespan.

---

## Repository Zones

The repository may contain several functional zones.

### Canonical Knowledge

Canonical knowledge contains maintained and reusable Knowledge Objects.

Examples:

```text
docs/
templates/
```

Canonical content should generally:

- follow naming standards
- use valid Markdown
- include appropriate metadata
- avoid unresolved placeholders
- be suitable for future retrieval
- have a clear maintenance purpose

---

### Source Material

Source material preserves information from which other knowledge may be derived.

Examples may include:

```text
docs/source-notes/
docs/references/
```

Source material should preserve the meaning of the original source and clearly distinguish:

- direct source information
- summaries
- interpretation
- applied learning
- recommendations

---

### Generated or Working Material

Generated and working material supports analysis, migration, indexing, or temporary workflows.

Examples may include:

```text
repository-index.txt
repository-tree.txt
phase-*-review.md
```

These files should not automatically be treated as canonical Knowledge Objects.

They may be:

- retained as working artifacts
- moved into an appropriate supporting directory
- promoted into managed objects
- regenerated
- deleted when no longer useful

---

### Tooling and Automation

Tooling supports validation, generation, migration, publishing, and integration.

Examples:

```text
scripts/
tools/
.github/
```

Tooling should remain separated from canonical knowledge content.

Scripts must not silently rewrite authoritative content without an explicit and reviewable workflow.

---

## Directory Organization

Directories should represent stable content families, functions, or domains.

Preferred examples:

```text
docs/architecture/
docs/career-development/
docs/source-notes/
templates/career-development/
scripts/
tools/
```

Avoid creating directories solely for:

- one temporary file
- a single date
- an uncertain future use
- minor metadata differences
- platform-specific copies of canonical content

Directory names should:

- use lowercase
- use hyphens instead of spaces
- be understandable without internal context
- remain stable over time
- avoid unnecessary abbreviations

---

## File Naming

Markdown filenames should use lowercase kebab case.

Preferred:

```text
knowledge-object-model.md
repository-contribution-guide.md
strategic-execution-plan.md
```

Avoid:

```text
Knowledge Object Model.md
knowledge_object_model.md
New Document FINAL 2.md
```

Numbered filenames may be used when sequence is structurally important.

Example:

```text
01-platform-vision.md
02-knowledge-object-model.md
03-metadata-standard.md
```

The sequence number is part of navigation, not the object’s identity.

Stable object identity must come from the metadata `id`.

---

## File Extensions

Use:

```text
.md
```

for Markdown knowledge content.

Use technology-appropriate extensions for scripts, structured data, and configuration files.

Do not rename non-Markdown formats to `.md` merely to make them appear compatible with the repository.

---

## Document Structure

A managed artifact in an explicitly governed family should generally contain:

1. YAML front matter
2. One level-one heading
3. Purpose or overview
4. Main content sections
5. Summary or conclusion when useful

Example:

```markdown
---
title: Example Guide
id: GDE-001
object_type: guide
status: draft
---

# Example Guide

## Purpose

...

## Guidance

...

## Summary

...
```

Supporting Markdown outside an explicitly governed artifact family is not required to use managed-artifact metadata. Repository structure, navigation, and maintenance guidance still apply according to the supporting file's role.

Not every supporting file requires this complete structure.

---

## Heading Standards

Use a single level-one heading:

```markdown
# Document Title
```

Use level-two headings for major sections:

```markdown
## Purpose
```

Use level-three headings for subsections:

```markdown
### Naming Rules
```

Do not skip heading levels without a clear structural reason.

Avoid using bold text as a substitute for headings.

Preferred:

```markdown
### Validation Rules
```

Avoid:

```markdown
**Validation Rules**
```

---

## Paragraph and List Standards

Use short, readable paragraphs.

Use lists when they improve scanning or comparison.

Avoid excessive nesting.

Preferred list depth:

```text
- primary item
  - supporting item
```

Avoid deeply nested structures unless the hierarchy is essential.

List entries should use consistent grammatical form.

---

## Code and Command Formatting

Use inline code for:

- filenames
- paths
- commands
- metadata fields
- identifiers
- short technical values

Example:

```markdown
Use the `status` field to describe lifecycle state.
```

Use fenced code blocks for multi-line examples.

Specify the language when known:

````markdown
```yaml
status: draft
```
````
