---
title: Platform Adapter Model
id: ARC-ADP-001
object_type: standard
status: draft
owner: Repository Architecture
version: "1.1.0"
canonical_path: docs/architecture/07-platform-adapter-model.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
    - ARC-MET-001
    - ARC-REL-001
    - ARC-REP-001
    - ARC-RET-001
---

# Platform Adapter Model

## Purpose

The Platform Adapter Model defines how canonical repository knowledge may be transformed, packaged, synchronized, or delivered for use in external AI platforms, applications, search systems, automation tools, and knowledge environments.

Its purpose is to preserve the repository as the authoritative knowledge source while allowing the same knowledge to be used effectively across multiple platforms.

The model supports:

- platform independence
- canonical-source preservation
- controlled transformation
- retrieval optimization
- synchronization
- traceability
- portability
- reduced duplication
- future platform changes

The repository should not be redesigned around the limitations of a single platform.

Platform-specific requirements should be handled through adapters whenever practical.

---

## Scope

This model applies when repository content is prepared for use in:

- AI projects
- custom assistants
- retrieval-augmented generation systems
- vector databases
- knowledge bases
- document management platforms
- note-taking systems
- search indexes
- websites
- internal applications
- automation workflows
- APIs
- external repositories
- generated exports

The model applies to both manual and automated adapters.

---

## Core Principle

The canonical Markdown repository remains the source of truth.

Platform adapters consume canonical repository content and produce platform-specific representations.

The preferred direction is:

```text
Canonical Repository
        ↓
Platform Adapter
        ↓
Platform Representation
```

Platform representations should not silently become independent sources of truth.

---

## Definitions

### Canonical Knowledge

The maintained repository representation of a Knowledge Object.

Canonical knowledge should:

- have a stable identity
- reside at its canonical path
- follow repository standards
- contain valid metadata
- remain reviewable through Git
- serve as the authoritative editable source

---

### Platform Adapter

A process, script, configuration, template, workflow, or integration that transforms canonical knowledge for use by another platform.

A platform adapter may implement one or more AI System Specifications. The specification defines authoritative system behavior and responsibilities; the adapter defines platform-specific implementation detail. An adapter does not replace its specifications and may not weaken specification-defined approval, safety, repository, privacy, or validation controls.

An adapter may:

- select content
- transform formatting
- map metadata
- split files
- combine files
- generate indexes
- remove unsupported syntax
- add platform-required wrappers
- publish content
- synchronize updates

---

### Platform Representation

The platform-specific output created by an adapter.

Examples include:

- a ChatGPT project knowledge file
- a Claude project document
- a Notion page
- a vector-search record
- a JSON retrieval index
- a website page
- an API payload
- an embedded document chunk

A platform representation is derived from canonical knowledge.

---

### Round-Trip Editing

A workflow in which changes made in a platform representation are synchronized back into the canonical repository.

Round-trip editing introduces additional risk and should be explicitly designed.

It should not be assumed by default.

---

## Design Principles

### 1. Canonical-First

Repository content should be authored and maintained in canonical Markdown whenever practical.

Platform-specific versions should be generated or deliberately adapted from that source.

---

### 2. Preserve Meaning

An adapter may change structure or formatting, but it should preserve the meaning of the source.

Transformations must not silently:

- remove important limitations
- alter requirements
- change lifecycle status
- invent metadata
- weaken source attribution
- convert draft content into approved guidance
- change stable identifiers

---

### 3. Keep Platform Logic Outside Canonical Content

Canonical files should not become overloaded with platform-specific syntax unless that syntax provides broad repository value.

Prefer:

```text
canonical content + adapter configuration
```

over:

```text
canonical content rewritten for each platform
```

---

### 4. Make Transformations Traceable

A platform representation should be traceable to:

- the canonical object ID
- canonical path
- adapter version
- source revision or commit
- generation date when useful
- destination platform

---

### 5. Avoid Competing Copies

Platform copies should not be independently maintained unless an explicit synchronization and ownership model exists.

Uncontrolled copies create:

- drift
- conflicting guidance
- unclear authority
- duplicated maintenance
- retrieval confusion

---

### 6. Use the Simplest Adapter That Works

Not every platform requires custom software.

An adapter may be:

- a documented manual workflow
- a Markdown template
- a PowerShell script
- a Python script
- a GitHub Action
- an API integration
- a publishing pipeline

Complexity should match demonstrated need.

---

### 7. Design for Replacement

Platforms change.

Adapters should make it possible to replace a destination platform without rewriting the canonical repository.

---

## Adapter Responsibilities

A platform adapter may perform one or more responsibilities.

### Selection

Choose which Knowledge Objects should be included.

Selection may use:

- stable IDs
- paths
- object types
- lifecycle statuses
- domains
- tags
- relationships
- explicit manifests

---

### Filtering

Exclude content unsuitable for the destination.

Examples:

- archived content
- drafts
- internal-only notes
- unsupported file types
- temporary artifacts
- duplicate objects
- platform-incompatible sections

Filtering rules should be documented.

---

### Transformation

Convert canonical Markdown into a destination-compatible format.

Examples:

- Markdown to HTML
- Markdown to plain text
- YAML metadata to JSON
- one document into multiple retrieval chunks
- multiple files into one platform knowledge package
- repository links into platform-safe references

---

### Metadata Mapping

Map repository metadata into destination fields.

Example:

| Repository field | Destination field |
|---|---|
| `id` | `source_id` |
| `title` | `document_title` |
| `object_type` | `content_type` |
| `status` | `lifecycle_status` |
| `canonical_path` | `source_path` |
| `tags` | `keywords` |

Mappings should not change the meaning of fields.

---

### Packaging

Arrange output into the structure required by the destination.

Examples:

- a ZIP archive
- a folder hierarchy
- one consolidated Markdown file
- a JSONL dataset
- an upload manifest
- a set of API requests
- a generated knowledge index

---

### Publication

Deliver the transformed representation to the target platform.

Publication may be:

- manual
- command-driven
- CI/CD-based
- API-based
- scheduled
- event-triggered

Publication should produce clear success or failure feedback.

---

### Synchronization

Detect and deliver changes after canonical content is updated.

Synchronization should define:

- trigger
- direction
- scope
- conflict behavior
- failure handling
- retry behavior
- ownership

---

### Validation

Confirm that transformed output remains valid and usable.

Validation may include:

- source object existence
- lifecycle eligibility
- metadata completeness
- destination schema validity
- link transformation
- content completeness
- chunk size
- encoding
- duplicate output detection

---

## Adapter Types

### Manual Adapter

A documented human process for preparing and transferring content.

Example:

1. select approved Markdown files
2. combine them into a platform upload document
3. remove unsupported front matter
4. upload to the target platform
5. record the source commit

Manual adapters are appropriate when:

- updates are infrequent
- content volume is small
- platform automation is unavailable
- human review is essential

---

### Template Adapter

A reusable template that reshapes a Knowledge Object for a destination.

Example:

```text
canonical prompt → custom-assistant instruction template
```

Template adapters are appropriate when:

- transformation is predictable
- destination structure is stable
- automation is unnecessary

---

### Scripted Adapter

A local script transforms and packages repository content.

Examples:

```text
PowerShell
Python
Node.js
```

Scripted adapters are appropriate when:

- transformations repeat
- multiple files are involved
- validation is needed
- manual work is error-prone

---

### CI/CD Adapter

A repository workflow generates or publishes platform representations after approved changes.

Examples:

- GitHub Actions
- build pipelines
- release workflows

CI/CD adapters are appropriate when:

- outputs must remain synchronized
- publication is repeatable
- repository governance is mature
- destination credentials can be managed safely

---

### API Adapter

An integration publishes or retrieves content through a destination API.

API adapters are appropriate when:

- the platform exposes supported APIs
- synchronization is frequent
- programmatic validation is possible
- access can be controlled securely

---

### Retrieval Adapter

A retrieval adapter converts repository content into search-ready representations.

Examples:

- chunked documents
- embeddings
- vector records
- metadata indexes
- hybrid-search datasets

Retrieval adapters should follow the Retrieval Strategy.

---

## Adapter Direction

### One-Way Export

Preferred default:

```text
Repository → Platform
```

The canonical repository is edited directly.

The platform receives derived representations.

This model minimizes ambiguity and synchronization risk.

---

### One-Way Import

Used when external material is brought into the repository:

```text
External Platform → Repository
```

Imported content should be reviewed before becoming canonical.

The import process should preserve:

- source identity
- original meaning
- source location
- import date
- transformation details

---

### Bidirectional Synchronization

Changes may flow in both directions:

```text
Repository ↔ Platform
```

This should be used only when:

- ownership is clear
- conflicts can be detected
- field mappings are stable
- edits can be attributed
- canonical authority is defined
- rollback is possible

Bidirectional synchronization should not be the default.

---

## Adapter Manifest

An adapter may use a manifest to define its behavior.

Example:

```yaml
adapter_id: ADP-CHATGPT-001
title: ChatGPT Project Knowledge Adapter
status: draft
source:
  include:
    object_ids:
      - ARC-VIS-001
      - ARC-KOM-001
      - ARC-MET-001
      - ARC-REL-001
      - ARC-REP-001
      - ARC-RET-001
      - ARC-ADP-001
  allowed_statuses:
    - approved
    - published
destination:
  platform: chatgpt
  format: markdown
transformation:
  preserve_headings: true
  include_front_matter: false
  include_source_footer: true
```

A manifest should remain simple and understandable.

---

## Adapter Identity

Reusable adapters should have stable identifiers.

Recommended pattern:

```text
ADP-PLATFORM-NUMBER
```

Examples:

```text
ADP-CHATGPT-001
ADP-CLAUDE-001
ADP-NOTION-001
ADP-VECTOR-001
ADP-WEB-001
```

Adapter IDs should identify the adapter, not the content being transformed.

---

## Source Selection

An adapter should define which objects are eligible.

Selection may be explicit:

```yaml
object_ids:
  - ARC-VIS-001
  - ARC-KOM-001
```

Or rule-based:

```yaml
object_types:
  - standard
allowed_statuses:
  - approved
  - published
```

Explicit selection provides control.

Rule-based selection provides scalability.

Both may be combined.

---

## Lifecycle Filtering

Adapters should respect object lifecycle.

Recommended default behavior:

| Status | Default adapter behavior |
|---|---|
| `published` | include |
| `approved` | include when appropriate |
| `review` | exclude unless explicitly requested |
| `draft` | exclude unless explicitly requested |
| `archived` | exclude unless historical use is required |

A development or testing adapter may deliberately include drafts.

That behavior should be visible.

---

## Transformation Rules

Transformation rules should be deterministic whenever practical.

A deterministic adapter should produce equivalent output when:

- the same source content is used
- the same configuration is used
- the same adapter version is used

Transformation rules should define:

- included sections
- excluded sections
- metadata handling
- heading handling
- link handling
- code-block handling
- chunking
- ordering
- output naming

---

## Metadata Preservation

At minimum, a platform representation should preserve or record:

```yaml
source_id:
source_title:
source_path:
source_status:
```

Recommended traceability metadata:

```yaml
source_commit:
adapter_id:
adapter_version:
generated_at:
destination_platform:
```

Platforms that do not support metadata may receive this information in a generated footer or companion manifest.

---

## Link Handling

Repository-relative links may not function in external platforms.

Adapters should define whether links are:

- preserved
- converted to absolute repository URLs
- replaced with stable IDs
- removed
- rewritten to destination references

A link should not be silently removed when it carries important meaning.

---

## Heading Handling

Adapters should preserve heading hierarchy whenever the destination supports it.

Headings improve:

- readability
- retrieval chunking
- semantic structure
- navigation
- summarization

When a platform has heading limitations, the adapter should use a consistent fallback.

---

## Chunking

Retrieval platforms may require documents to be divided into chunks.

Chunking should prefer semantic boundaries such as:

- headings
- sections
- paragraphs
- list groups
- code blocks

Avoid splitting:

- YAML front matter
- sentences
- tables
- code blocks
- tightly connected procedures

Each chunk should retain enough context to be understood.

---

## Chunk Metadata

A retrieval chunk should identify its source.

Example:

```yaml
source_id: ARC-RET-001
source_title: Retrieval Strategy
source_path: docs/architecture/06-retrieval-strategy.md
section: Retrieval Sequence
chunk_index: 4
source_status: draft
```

Chunk IDs may be generated, but they should remain traceable to the parent Knowledge Object.

---

## Consolidated Packages

Some platforms work better with fewer files.

An adapter may combine multiple canonical objects into one package.

A consolidated package should:

- preserve document boundaries
- identify each source object
- preserve headings
- use a predictable order
- avoid merging conflicting content
- include generation metadata

Example order:

1. platform vision
2. knowledge object model
3. metadata standard
4. relationship model
5. repository standards
6. retrieval strategy
7. platform adapter model
8. governance model

---

## Platform-Specific Instructions

Platform-specific instructions may be required for:

- file limits
- file-size limits
- supported formats
- metadata restrictions
- context limits
- upload procedures
- API schemas
- retrieval behavior

These requirements should be documented in the adapter, not embedded throughout canonical content.

---

## Platform Profiles

A platform profile may describe destination capabilities.

Example:

```yaml
platform: example-ai-platform
supported_formats:
  - markdown
  - text
supports_yaml_front_matter: false
supports_relative_links: false
maximum_file_size: platform-defined
preferred_packaging: consolidated-markdown
```

Platform profiles should be updated when destination behavior changes.

---

## Generated Output Location

Generated representations should be separated from canonical content.

Possible locations:

```text
build/
dist/
exports/
generated/
```

Generated output should normally be excluded from Git unless there is a clear reason to version it.

If generated output is committed, it should be clearly labeled.

---

## Source-of-Truth Rules

The canonical repository remains authoritative unless an explicitly approved exception exists.

A platform representation must not become authoritative merely because:

- it was uploaded most recently
- it is easier to access
- it contains formatting changes
- it was edited in the platform
- it appears in search results first

Authority should be based on repository governance.

---

## Drift Detection

Drift occurs when a platform representation no longer matches its canonical source.

Drift detection may compare:

- source commit
- content hash
- version
- last-updated date
- generation timestamp
- adapter manifest
- destination record

Drift should be resolved by regenerating the platform representation or deliberately updating the canonical source.

---

## Conflict Handling

When platform content differs from canonical content:

1. identify the differences
2. determine where the change originated
3. identify the authoritative source
4. preserve any unique platform changes
5. decide whether canonical content should be updated
6. regenerate or resynchronize
7. document unresolved conflicts

Do not silently overwrite meaningful changes.

---

## Error Handling

Adapters should fail clearly when they encounter:

- missing source files
- duplicate stable IDs
- invalid metadata
- unsupported lifecycle states
- invalid manifests
- destination authentication failures
- incomplete uploads
- transformation errors
- conflicting source objects

Failures should identify:

- what failed
- which object was affected
- whether any output was published
- what corrective action is needed

---

## Security

Adapters may handle:

- API credentials
- access tokens
- private repository content
- internal knowledge
- personal information
- confidential business content

Credentials must not be stored in canonical Markdown files.

Use approved secret-management methods such as:

- environment variables
- repository secrets
- platform credential stores
- secure local configuration

Adapters should publish only content authorized for the destination.

---

## Privacy and Access Control

An adapter should consider:

- source sensitivity
- destination visibility
- user permissions
- data retention
- external sharing
- platform training policies
- account ownership

A technically successful publication may still be inappropriate if the destination does not have the correct access controls.

---

## Adapter Validation

Before publication, validate:

1. The source objects exist.
2. The source IDs are unique.
3. Lifecycle states are eligible.
4. Canonical paths are valid.
5. Required relationships resolve.
6. Transformations preserve meaning.
7. Unsupported syntax is handled.
8. Output filenames are predictable.
9. destination limits are satisfied.
10. traceability metadata is present.
11. sensitive content is authorized.
12. the destination operation completed successfully.

---

## Adapter Testing

Adapters should be tested using representative content.

Tests may include:

- Markdown headings
- YAML front matter
- lists
- nested lists
- tables
- code blocks
- links
- long documents
- multiple object types
- archived objects
- missing metadata
- invalid relationships
- non-ASCII characters

Testing should verify both formatting and meaning preservation.

---

## Versioning

Adapters should use versions when transformation behavior may change.

Example:

```yaml
adapter_version: "1.0.0"
```

A version change may be appropriate when:

- field mappings change
- filtering rules change
- packaging changes
- chunking changes
- link behavior changes
- destination schemas change
- synchronization behavior changes

---

## Change Management

When an adapter changes, review:

- affected destinations
- existing platform representations
- manifests
- generated indexes
- synchronization workflows
- validation rules
- documentation
- rollback needs

A changed adapter may require regenerated outputs even when canonical content has not changed.

---

## Manual Publication Record

A manual adapter may record publication details.

Example:

```yaml
adapter_id: ADP-CHATGPT-001
source_commit: abc1234
published_at: 2026-07-28
published_by: Sean Rogers
destination: ChatGPT Project
result: success
```

This record may be maintained in a deployment log when useful.

---

## Automation Maturity

Adapter automation should progress incrementally.

### Stage 1: Documented Manual Process

Define:

- source files
- transformation steps
- destination
- validation
- ownership

### Stage 2: Local Script

Automate repetitive transformation and packaging.

### Stage 3: Validated Build

Add deterministic output and validation.

### Stage 4: Automated Publication

Publish through a controlled integration.

### Stage 5: Drift Monitoring

Detect outdated platform representations.

### Stage 6: Managed Synchronization

Support carefully controlled bidirectional workflows when justified.

---

## Example Adapter Workflow

A one-way knowledge adapter may follow this sequence:

1. Synchronize the repository.
2. Read the adapter manifest.
3. Locate eligible Knowledge Objects.
4. Validate metadata and status.
5. Retrieve canonical content.
6. Apply transformation rules.
7. generate the platform package.
8. validate the generated output.
9. publish to the destination.
10. record the source commit and result.
11. report failures or warnings.
12. preserve the repository as the source of truth.

---

## AI Platform Adapter Example

An adapter preparing architecture content for an AI project may:

1. select all approved architecture standards
2. order them by handbook sequence
3. preserve titles and headings
4. remove unsupported YAML front matter
5. add a source header for each document
6. combine them into one Markdown package
7. include the canonical ID and path
8. validate package size
9. upload the package
10. record the source commit

---

## Notion Adapter Example

A Notion adapter may:

- create one page per Knowledge Object
- map titles to page titles
- map tags to multi-select fields
- map status to a status property
- preserve stable IDs
- convert relative links
- store the canonical repository path
- treat Notion as a published representation

Edits in Notion should not automatically replace repository content unless round-trip synchronization is explicitly implemented.

---

## Vector Retrieval Adapter Example

A vector retrieval adapter may:

- select published objects
- divide documents by headings
- generate chunk metadata
- create embeddings
- store stable IDs and source paths
- exclude archived objects
- preserve source status
- support filtering by object type and domain

The vector store remains an index of canonical knowledge, not the canonical source itself.

---

## Platform Adapter Documentation

Each reusable adapter should document:

- purpose
- destination
- source-selection rules
- lifecycle rules
- transformations
- metadata mapping
- packaging
- publication process
- validation
- security
- ownership
- limitations
- version
- rollback or recovery

---

## Anti-Patterns

Avoid:

### Platform-First Authoring

Creating the authoritative content directly in each platform without a canonical repository source.

### Copy-and-Forget

Uploading a copy without recording its source or update process.

### Silent Transformation

Removing or changing content without documenting the rule.

### Independent Editing

Allowing multiple platform copies to evolve separately.

### Hidden Status Changes

Publishing drafts as if they were approved.

### Untraceable Chunks

Creating retrieval records that cannot be connected to their source objects.

### Credential Leakage

Embedding tokens or secrets in repository content.

### Overengineered Integration

Building complex synchronization before the need is demonstrated.

---

## Success Measures

Adapter quality may be evaluated through:

- percentage of platform content traceable to canonical objects
- frequency of content drift
- publication failure rate
- time required to publish updates
- duplicate platform copies
- transformation defects
- retrieval accuracy
- percentage of eligible objects successfully adapted
- number of unsupported manual steps
- ability to replace a destination platform

---

## Maintenance

Review adapters when:

- the destination platform changes
- repository metadata changes
- lifecycle rules change
- retrieval requirements change
- file limits change
- publication errors increase
- content drift becomes common
- security requirements change
- a platform is replaced

Adapters should be retired when they no longer serve an active destination.

---

## Minimum Adapter Standard

A minimally acceptable adapter should define:

1. source objects
2. destination platform
3. transformation rules
4. lifecycle eligibility
5. output structure
6. traceability method
7. validation steps
8. ownership
9. error handling
10. update process

---

## Summary

The Platform Adapter Model allows repository knowledge to be used across external platforms without sacrificing canonical control.

Adapters should be:

- canonical-first
- traceable
- deterministic when practical
- lifecycle-aware
- platform-specific without changing the repository core
- secure
- replaceable
- proportional to demonstrated need

The repository remains the authoritative source.

Platform representations are controlled, traceable, and replaceable expressions of that source.

---

## Revision History

| Version | Status | Summary |
|---|---|---|
| `"1.0"` | `draft` | Initial platform adapter architecture model. |
| `"1.1.0"` | `draft` | Aligned managed metadata and established the authority boundary between AI System Specifications and platform-adapter implementations. |
