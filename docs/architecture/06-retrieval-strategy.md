---
title: Retrieval Strategy
id: ARC-RET-001
object_type: standard
status: draft
owner: Repository Architecture
version: "1.1.0"
canonical_path: docs/architecture/06-retrieval-strategy.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
    - ARC-MET-001
    - ARC-REL-001
    - ARC-REP-001
  governs:
    - ARC-ADP-001
---

# Retrieval Strategy

## Purpose

The Retrieval Strategy defines how humans, AI assistants, search tools, and future platform integrations should locate, select, interpret, and use knowledge contained in the repository.

Its purpose is to improve:

- retrieval accuracy
- contextual relevance
- source selection
- repository navigation
- AI response quality
- traceability
- maintainability
- efficient use of context windows

The strategy is intentionally lightweight.

It does not require a complex vector database, knowledge graph, or search platform to provide value.

The repository should remain useful through ordinary file navigation, GitHub search, metadata, Markdown links, indexes, and targeted AI retrieval while remaining compatible with more advanced retrieval systems in the future.

---

## Scope

This strategy applies to retrieval across:

- architecture documents
- standards
- frameworks
- guides
- prompts
- templates
- source notes
- learning records
- references
- indexes
- supporting repository documentation

It applies to retrieval performed by:

- repository contributors
- AI assistants
- local search tools
- GitHub search
- automated scripts
- future retrieval-augmented generation systems
- platform adapters

---

## Retrieval Objectives

A successful retrieval process should help a user or system determine:

1. Which object is most relevant?
2. Which object is authoritative?
3. Which object is current?
4. What supporting context is necessary?
5. Which related objects should also be reviewed?
6. What information came directly from repository sources?
7. What information remains uncertain or unsupported?

Retrieval should prioritize useful context rather than maximum context.

---

## Design Principles

### 1. Retrieve Before Generating

When a request depends on repository knowledge, the relevant repository content should be retrieved before an answer, recommendation, or artifact is generated.

Do not rely on remembered conversation context when the repository contains a maintained source.

---

### 2. Prefer Canonical Knowledge

When multiple files address the same subject, prefer the maintained canonical Knowledge Object.

Canonical objects should generally be favored over:

- temporary working files
- generated reports
- duplicate exports
- outdated drafts
- platform-specific copies
- unstructured conversation history

---

### 3. Retrieve the Smallest Useful Context

Retrieval should provide enough context to answer accurately without automatically loading every potentially related file.

Preferred sequence:

1. locate the primary object
2. inspect its metadata and summary
3. retrieve the relevant sections
4. follow relationships only when needed
5. expand context when uncertainty remains

---

### 4. Preserve Source Boundaries

Retrieved content should remain distinguishable from:

- interpretation
- synthesis
- recommendations
- assumptions
- outside research
- generated content

An AI assistant should not silently merge repository facts with unsupported conclusions.

---

### 5. Use Multiple Retrieval Signals

Retrieval should not depend on filenames alone.

Useful signals include:

- title
- stable ID
- object type
- domain
- tags
- status
- canonical path
- relationships
- headings
- body content
- directory location
- recency
- explicit user references

---

### 6. Favor Stable References

Stable IDs should be used when retrieving or connecting managed Knowledge Objects.

File paths remain useful for navigation but may change over time.

---

### 7. Retrieval Quality Is More Important Than Retrieval Volume

More retrieved content does not automatically produce a better result.

Large context sets may introduce:

- duplicate information
- conflicting drafts
- irrelevant details
- outdated guidance
- increased processing cost
- reduced answer focus

---

## Retrieval Layers

The repository supports retrieval through several complementary layers.

### Layer 1: Directory Navigation

Directory structure provides the first retrieval signal.

Examples:

```text
docs/architecture/
docs/career-development/
docs/source-notes/
templates/
```

Directory navigation is useful when:

- the content family is known
- the user wants to browse
- the repository is relatively small
- a canonical location has been established

Directory location should not be treated as the only classification signal.

---

### Layer 2: Filenames and Titles

Filenames and titles provide human-readable discovery.

Example:

```text
03-metadata-standard.md
```

```yaml
title: Metadata Standard
```

Retrieval systems should inspect both.

The title may provide more semantic meaning, while the filename provides a stable navigation convention.

---

### Layer 3: Metadata

Metadata supports structured filtering and classification.

Important retrieval fields include:

```yaml
title:
id:
object_type:
status:
domain:
tags:
canonical_path:
relationships:
```

Metadata should help narrow the candidate set before full document content is loaded.

Retrieval systems should prefer canonical object types and lifecycle values. During the controlled compatibility period, they may read documented legacy field order, object types, statuses, and two-part versions, but must treat them as migration warnings rather than permanent controlled values.

---

### Layer 4: Headings and Sections

Headings allow retrieval of targeted sections rather than complete documents.

Examples:

```markdown
## Validation Rules
## Migration Guidance
## Git Workflow
```

Section-level retrieval is preferred when:

- the document is long
- the question is narrow
- only one rule or process is needed
- context-window efficiency matters

---

### Layer 5: Full-Text Search

Full-text search identifies exact terms, phrases, examples, and concepts contained in document bodies.

It is useful when:

- metadata does not fully describe the topic
- terminology is specific
- a user recalls a phrase rather than a title
- content exists across multiple object families

Full-text matches should be evaluated for authority and lifecycle status before use.

---

### Layer 6: Relationships

Relationships help retrieval expand from one object to another.

Examples:

```yaml
relationships:
  references:
    - ARC-MET-001
  implements:
    - ARC-REP-001
```

Relationship expansion should be selective.

An approved artifact family may use flat relationship fields instead:

```yaml
references:
  - ARC-MET-001
implements:
  - ARC-REP-001
```

Retrieval systems should recognize both approved representations during migration and must not count the same relationship twice. Existing nested architecture relationships remain valid and do not require automatic conversion.

Do not retrieve every connected object automatically.

Follow relationships when they materially improve:

- interpretation
- dependency understanding
- source traceability
- governance
- implementation guidance

---

### Layer 7: Indexes

Indexes may provide curated or generated retrieval entry points.

Indexes may organize content by:

- domain
- object type
- lifecycle status
- date
- project
- skill
- source
- repository path

Indexes should point to canonical objects rather than create competing copies.

---

## Retrieval Sequence

The recommended retrieval sequence is:

### Step 1: Resolve the Request

Identify:

- the user’s objective
- the requested deliverable
- relevant subject areas
- expected level of detail
- whether the answer must come from repository sources
- whether current external information is required

---

### Step 2: Locate Candidate Objects

Search using combinations of:

- exact title
- stable ID
- key phrases
- domain
- tags
- object type
- relevant directory
- content keywords

Use both precision and recall searches when practical.

---

### Step 3: Evaluate Candidates

Evaluate candidate objects using:

- relevance
- authority
- lifecycle status
- recency
- completeness
- canonical status
- source quality
- relationship to the request

Do not select a file solely because it contains the requested keyword.

---

### Step 4: Select the Primary Object

Choose the object that best represents the authoritative or directly relevant source.

A primary object should normally be:

- canonical
- current
- directly relevant
- sufficiently complete
- appropriately scoped

---

### Step 5: Retrieve Relevant Sections

Retrieve only the sections needed to answer the request accurately.

Expand to the full document when:

- the request asks for a complete summary
- definitions depend on multiple sections
- the document is short
- contextual dependencies are unclear
- important limitations appear elsewhere

---

### Step 6: Follow Relationships

Retrieve related objects when necessary.

Examples:

- retrieve a governing standard
- retrieve a source object
- retrieve an implementation guide
- retrieve a superseding document
- retrieve a referenced framework

---

### Step 7: Identify Conflicts or Gaps

Before generating the result, determine whether:

- multiple objects disagree
- the selected object is incomplete
- the object is archived
- required source material is missing
- the requested conclusion is unsupported
- outside research is required

Conflicts and gaps should be disclosed rather than silently resolved.

---

### Step 8: Generate the Response or Artifact

The result should:

- answer the request directly
- preserve relevant repository terminology
- distinguish source content from inference
- cite or identify the source objects when practical
- avoid unsupported additions
- preserve important limitations
- remain proportional to the user’s request

---

## Authority Selection

When multiple objects provide relevant content, use the following priority order unless the request requires otherwise:

1. approved or published canonical object
2. current architecture standard
3. current maintained guide or framework
4. reviewed source note
5. current draft managed object
6. supporting repository documentation
7. working or generated artifact
8. archived object
9. unstructured historical content

This order is guidance rather than an absolute rule.

A source note may be more authoritative than a framework when the question asks what the original source stated.

---

## Lifecycle-Aware Retrieval

Lifecycle status should influence selection.

### `published`

Use for active operational guidance.

### `approved`

Use as accepted authoritative content that may not yet be broadly operationalized.

### `review`

Use cautiously and identify that review is incomplete.

### `draft`

Use when no stronger source exists or when the user explicitly requests draft content.

### `archived`

Use for historical analysis, traceability, or when no replacement exists.

Archived content should not be presented as current guidance without qualification.

---

## Canonical Versus Supporting Content

Canonical content should be preferred when the user asks:

- what the repository standard is
- what process should be followed
- what architecture has been adopted
- which version should be used
- what guidance is authoritative

Supporting content may be preferred when the user asks:

- how a decision was reached
- what a source originally said
- what changed during a project
- what historical context exists
- what working analysis was produced

---

## Query Construction

Effective retrieval queries should combine specific and broad terms.

### Precision Query

A precision query targets the expected object or concept.

Example:

```text
"Metadata Standard" required fields ARC-MET-001
```

### Recall Query

A recall query uses a smaller set of likely terms.

Example:

```text
required metadata
```

### Relationship Query

A relationship query searches for connected objects.

Example:

```text
objects that implement ARC-MET-001
```

### Status Query

A status query narrows by lifecycle state.

Example:

```text
published repository contribution guide
```

---

## Retrieval by Stable ID

When a stable ID is known, retrieve by ID first.

Example:

```text
ARC-RET-001
```

The retrieval process should then:

1. locate the object containing that ID
2. confirm the title and canonical path
3. inspect status
4. retrieve relevant sections
5. follow relationships when needed

Duplicate IDs should be treated as a repository integrity issue.

---

## Section-Level Retrieval

Long documents should be designed for section-level retrieval.

Effective sections:

- use descriptive headings
- contain coherent guidance
- minimize dependencies on distant paragraphs
- define terms where necessary
- avoid excessive repetition

A retrieved section may require adjacent context when it contains:

- undefined terms
- exceptions
- prerequisites
- references to earlier rules
- lifecycle conditions

---

## Retrieval Sets

Some requests require multiple objects.

A retrieval set should include only objects that serve a clear role.

Example:

| Role | Object |
|---|---|
| governing vision | `ARC-VIS-001` |
| object definition | `ARC-KOM-001` |
| metadata rules | `ARC-MET-001` |
| relationship rules | `ARC-REL-001` |
| operational standards | `ARC-REP-001` |

Each object should contribute distinct value.

Avoid retrieving several documents that repeat the same guidance.

---

## Conflict Handling

When retrieved objects conflict:

1. identify the conflicting statements
2. compare status and authority
3. inspect dates and versions
4. check for superseding relationships
5. determine whether the conflict is intentional
6. present the conflict when it cannot be resolved safely

Do not silently combine incompatible rules.

---

## Missing Information

When the repository does not support a requested conclusion:

- state what was found
- identify what is missing
- avoid inventing the missing information
- distinguish reasonable inference from documented fact
- request additional source material when necessary

External research may be used when explicitly requested or when current verification is necessary.

External findings should remain distinguishable from repository-derived content.

---

## Retrieval for AI Assistants

An AI assistant working with this repository should:

1. identify whether repository knowledge is required
2. retrieve before answering
3. prefer canonical objects
4. inspect metadata and lifecycle status
5. retrieve relevant sections
6. follow meaningful relationships
7. preserve source terminology
8. identify unsupported conclusions
9. avoid treating generated content as verified
10. cite or identify source objects when practical

The assistant should not claim repository support when it has not retrieved the relevant content.

---

## Context-Window Management

AI retrieval should minimize unnecessary context.

Preferred techniques include:

- section-level retrieval
- metadata filtering
- stable-ID lookup
- retrieval of summaries before full documents
- removal of duplicate objects
- exclusion of archived content unless needed
- staged expansion of related objects
- compact source attribution

The goal is to maximize relevant information per retrieved token.

---

## Retrieval Summaries

A retrieval summary may be created to help an AI system understand a document before loading the complete object.

A useful summary should include:

- title
- stable ID
- object type
- status
- purpose
- major sections
- key relationships
- retrieval keywords
- known limitations

Retrieval summaries must not silently replace canonical source content.

---

## Retrieval Indexes

The repository may generate structured indexes containing fields such as:

```yaml
title:
id:
object_type:
status:
canonical_path:
domain:
tags:
relationships:
headings:
```

Generated indexes should:

- identify their generated nature
- be reproducible
- avoid becoming independent sources of truth
- link back to canonical files
- be refreshed when repository content changes

---

## Platform Independence

The retrieval strategy should remain independent of a single AI platform or search vendor.

Canonical repository content should remain usable through:

- local filesystem search
- GitHub
- command-line tools
- IDE search
- AI project files
- retrieval APIs
- vector search
- knowledge graph tools

Platform-specific optimization should be implemented through adapters rather than by weakening canonical repository standards.

---

## Retrieval Quality Checks

Before using retrieved content, confirm:

1. Is the object directly relevant?
2. Is it canonical or supporting?
3. Is its lifecycle status appropriate?
4. Is a newer replacement available?
5. Are the relevant sections complete?
6. Are relationships needed for interpretation?
7. Does another object conflict with it?
8. Is the requested conclusion supported?
9. Is the source repository-derived or externally derived?
10. Can the result identify its source basis?

---

## Retrieval Failure Modes

Common retrieval failures include:

### Keyword-Only Selection

Selecting a file because it contains a term without evaluating authority or context.

### Over-Retrieval

Loading many loosely related files and reducing answer focus.

### Under-Retrieval

Using one isolated section without retrieving required definitions or exceptions.

### Draft Confusion

Presenting draft content as approved policy.

### Duplicate Confusion

Selecting a platform copy instead of the canonical source.

### Archived Guidance

Using replaced guidance without checking for a superseding object.

### Unsupported Synthesis

Generating conclusions not supported by the retrieved sources.

### Context Substitution

Using remembered conversation content instead of the maintained repository object.

---

## Validation

Retrieval-related validation may include:

- duplicate IDs
- missing canonical paths
- unrecognized statuses
- broken relationships
- missing relationship targets
- stale generated indexes
- broken Markdown links
- archived objects without replacements
- duplicate canonical content
- objects without useful titles
- documents with weak heading structure

Validation should initially provide warnings unless repository integrity is at risk.

---

## Incremental Implementation

The retrieval strategy may be implemented progressively.

### Stage 1: File and Directory Retrieval

Use:

- filenames
- paths
- headings
- full-text search
- Markdown links

### Stage 2: Metadata-Aware Retrieval

Add filtering by:

- ID
- object type
- status
- domain
- tags
- canonical path

### Stage 3: Relationship-Aware Retrieval

Use relationships for:

- dependency expansion
- source tracing
- governance
- replacement detection

### Stage 4: Generated Retrieval Indexes

Generate searchable indexes from repository metadata and headings.

### Stage 5: Platform Adapters

Transform canonical content and indexes for specific AI or search platforms.

### Stage 6: Advanced Retrieval

Add technologies such as:

- embeddings
- vector search
- hybrid search
- reranking
- knowledge graphs

Advanced retrieval should be adopted only when it provides measurable value beyond simpler methods.

---

## Success Measures

Retrieval quality may be evaluated through:

- percentage of requests resolved using canonical sources
- reduction in irrelevant context
- reduction in unsupported responses
- retrieval accuracy
- broken-link frequency
- duplicate-ID frequency
- time required to locate authoritative content
- number of unresolved source conflicts
- user confidence in retrieved answers

Metrics should remain proportional to repository scale and use.

---

## Maintenance

The retrieval strategy should be reviewed when:

- repository scale changes materially
- new content families are introduced
- search quality declines
- platform adapters are added
- metadata fields change
- relationship types change
- users repeatedly fail to locate content
- AI systems retrieve outdated or irrelevant objects

Changes should preserve the repository’s lightweight and platform-independent design.

---

## Minimum Retrieval Workflow

The minimum safe retrieval workflow is:

1. Understand the request.
2. Search for relevant Knowledge Objects.
3. Identify the primary object.
4. Confirm status and canonical path.
5. Retrieve the relevant sections.
6. Follow relationships when needed.
7. identify conflicts or missing information.
8. Generate the answer from supported content.
9. Distinguish source material from inference.
10. Identify the repository basis when practical.

---

## Summary

The Retrieval Strategy provides a practical framework for locating and using repository knowledge.

Retrieval should be:

- canonical-first
- metadata-aware
- relationship-aware
- section-oriented
- lifecycle-aware
- source-grounded
- context-efficient
- platform-independent
- progressively enhanced

The objective is not to retrieve the most content.

The objective is to retrieve the smallest authoritative set of knowledge needed to produce a reliable and useful result.
