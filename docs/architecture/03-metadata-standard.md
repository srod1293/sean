---
id: ARC-MET-001
object_type: architecture-standard
title: Metadata Standard
status: draft
owner: Repository Architecture
version: "1.0"
canonical_path: docs/architecture/03-metadata-standard.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
---

# Metadata Standard

## Purpose

The Metadata Standard defines how managed Knowledge Objects are described within this repository.

Its purpose is to provide enough structured information to support:

- human understanding
- repository navigation
- AI retrieval
- stable cross-references
- future automation
- gradual governance

The standard intentionally keeps required metadata minimal.

Not every Markdown file is required to use this schema. Supporting files may remain lightweight when additional metadata would not provide meaningful value.

---

## Scope

This standard applies to managed Knowledge Objects as defined by the [Knowledge Object Model](02-knowledge-object-model.md).

Examples include:

- architecture documents
- standards
- frameworks
- guides
- templates
- prompts
- source notes
- learning records
- references
- indexes

Supporting repository files such as temporary notes, generated outputs, redirects, and simple navigation files are not automatically required to comply.

---

## Design Principles

### 1. Minimal Required Metadata

Only metadata needed for identity, classification, understanding, and lifecycle management should be required.

### 2. Human-Readable Values

Metadata should remain understandable without specialized tools.

### 3. Stable Identity

Identifiers should remain stable even when titles, content, or file locations change.

### 4. Progressive Adoption

Existing files should be updated gradually when they are materially revised or promoted into managed Knowledge Objects.

### 5. Extensible Structure

Object-specific fields may be added when they serve a clear retrieval, governance, or operational purpose.

### 6. No Empty Metadata

Optional fields should be omitted when no meaningful value is available.

Do not add empty keys merely to satisfy a template.

---

## YAML Front Matter

Metadata must be stored as YAML front matter at the beginning of a managed Knowledge Object.

The opening delimiter must be the first line of the file.

```yaml
---
title: Example Knowledge Object
status: draft
---
```

Rules:

- Use `---` to open and close the metadata block.
- Place no content before the opening delimiter.
- Use spaces rather than tabs.
- Use lowercase field names.
- Use hyphens in controlled values where multiple words are required.
- Preserve valid YAML syntax.
- Do not define the same field more than once.

---

## Required Metadata

Managed Knowledge Objects require four fields:

```yaml
---
id: GDE-001
object_type: guide
title: Example Guide
status: draft
---
```

| Field | Purpose |
|---|---|
| `id` | Provides a stable identifier for the Knowledge Object |
| `object_type` | Classifies the object according to the Knowledge Object Model |
| `title` | Provides its human-readable name |
| `status` | Describes its current lifecycle state |

These requirements apply only to managed Knowledge Objects.

Supporting repository files are not required to use all four fields.
### Architecture Handbook Requirements

Architecture Handbook documents located under docs/architecture/ require the
four universal metadata fields plus:

```yaml
owner:
version:
canonical_path:
```

These additional fields support:

- clear maintenance responsibility
- meaningful version tracking
- canonical repository routing
- architecture governance
- reliable human and AI navigation

These fields remain recommended rather than universally required for other
managed Knowledge Objects unless an object-specific standard makes them
mandatory.

---

## Field Definitions

### `id`

Provides the stable identity of a managed Knowledge Object.

```yaml
id: ARC-MET-001
```

Requirements:

- must be unique within the repository
- must not be reused
- should remain unchanged if the file moves
- should remain unchanged if the title changes
- should use uppercase letters, numbers, and hyphens
- should not contain spaces

Recommended structure:

```text
PREFIX-SUBJECT-NUMBER
```

Examples:

```text
ARC-VIS-001
ARC-KOM-001
ARC-MET-001
SRC-001
LRN-001
PRM-001
```

The identifier should remain short and stable.

Do not encode information that is likely to change, such as:

- file path
- owner
- status
- publication date
- version

---

### `object_type`

Classifies the Knowledge Object.

```yaml
object_type: guide
```

Canonical values currently include:

- `architecture`
- `standard`
- `framework`
- `guide`
- `template`
- `prompt`
- `source-note`
- `learning-record`
- `reference`
- `index`

The existing value `architecture-standard` may continue to be used by architecture handbook documents while the repository transitions toward the canonical object types.

New object types should not be introduced solely to describe a topic, department, platform, or file location.

Use fields such as `domain`, `tags`, or directory structure for those distinctions.

---

### `title`

Provides the human-readable name of the object.

```yaml
title: Metadata Standard
```

Requirements:

- use plain language
- use title case when appropriate
- match the document’s primary heading whenever practical
- do not include the stable identifier
- do not include the repository path

Preferred:

```yaml
title: Knowledge Object Model
```

Avoid:

```yaml
title: ARC-KOM-001 - Knowledge Object Model.md
```

---

### `status`

Describes the lifecycle state of the object.

```yaml
status: draft
```

Canonical values:

| Status | Meaning |
|---|---|
| `draft` | Content is being developed |
| `review` | Content is ready for evaluation |
| `approved` | Content has been accepted as authoritative |
| `published` | Content is actively available for operational use |
| `archived` | Content is retained but no longer active |

Use lowercase values.

Existing capitalization differences may be corrected gradually when files are updated.

---

## Recommended Metadata

The following fields are recommended when they provide practical value.

### `owner`

Identifies the person, team, or function responsible for maintaining the object.

```yaml
owner: Repository Architecture
```

The owner does not need to be the original author.

---

### `version`

Identifies a meaningful document version.

```yaml
version: "1.0"
```

Use quotation marks when a value could otherwise be interpreted as a number.

Version metadata is recommended for:

- architecture documents
- standards
- reusable prompts
- templates
- operational frameworks

Minor editorial changes do not always require a version change.

---

### `canonical_path`

Identifies the expected repository location.

```yaml
canonical_path: docs/architecture/03-metadata-standard.md
```

This field is recommended for foundational or frequently referenced objects.

Use repository-relative paths with forward slashes.

Do not include:

- drive letters
- local user directories
- GitHub URLs
- leading slashes

---

### `created`

Records the date the managed object was created.

```yaml
created: 2026-07-28
```

Use ISO 8601 date format:

```text
YYYY-MM-DD
```

---

### `last_updated`

Records the date of the latest material revision.

```yaml
last_updated: 2026-07-28
```

Do not update this field for insignificant formatting or spelling corrections unless operational requirements call for it.

---

### `description`

Provides a concise explanation of the object.

```yaml
description: Defines the required and optional metadata used by managed Knowledge Objects.
```

Use this when the title alone does not provide sufficient retrieval context.

---

### `domain`

Identifies one or more broad subject areas.

```yaml
domain:
  - enterprise-ai
  - knowledge-management
```

Domains should remain broad and relatively stable.

Avoid using `domain` for temporary initiatives or highly specific keywords.

---

### `tags`

Provides flexible retrieval terms.

```yaml
tags:
  - metadata
  - markdown
  - repository-architecture
```

Tags should:

- use lowercase
- use hyphens instead of spaces
- avoid unnecessary duplication
- describe concepts that improve discovery

Tags are optional and should not become a substitute for clear titles, object types, or domains.

---

### `relationships`

Records meaningful relationships to other managed Knowledge Objects.

```yaml
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
```

Relationship targets must use stable Knowledge Object IDs.

Do not use conceptual slugs, titles, filenames, or file paths as relationship
targets when the target is a managed Knowledge Object.

Concepts that do not exist as managed Knowledge Objects should be represented
through the document body, domain, or 	ags rather than through
elationships.

Relationship keys must use the controlled vocabulary defined by the
Relationship Model:

```yaml
relationships:
  references:
  governs:
  depends_on:
  extends:
  supports:
```

Inverse descriptions such as "is governed by" describe how a canonical
relationship may be read from the opposite direction. They are not separate
metadata keys.

Use governs in the authoritative source object rather than introducing an
unsupported governed_by field.

The relationship model is defined in:

```text
docs/architecture/04-relationship-model.md
```

Relationships should be omitted when they do not provide useful context.

---

## Object-Specific Metadata

Some Knowledge Object types require fields beyond the universal metadata standard.

Examples include:

### Source Notes

```yaml
source_type: video
source_title: Example Source
source_url: https://example.com
date_reviewed: 2026-07-28
```

### Learning Records

```yaml
date_completed: 2026-07-28
training_provider: Example Provider
skills:
  - prompt-engineering
  - workflow-design
```

### Prompts

```yaml
assistant_role: Strategic Execution Architect
intended_use: Partnership planning and execution
supported_modes:
  - analysis
  - execution
```

Object-specific fields should be documented by the template or standard governing that object type.

They do not become universal requirements merely because they appear in one content family.

---

## Complete Minimal Example

```yaml
---
id: GDE-001
object_type: guide
title: Repository Contribution Guide
status: draft
---
```

This is sufficient for a basic managed Knowledge Object.

---

## Complete Extended Example

```yaml
---
id: ARC-MET-001
object_type: architecture-standard
title: Metadata Standard
description: Defines metadata requirements for managed Knowledge Objects.
status: draft
owner: Repository Architecture
version: "1.0"
created: 2026-07-28
last_updated: 2026-07-28
canonical_path: docs/architecture/03-metadata-standard.md
domain:
  - enterprise-ai
  - knowledge-management
tags:
  - metadata
  - markdown
  - repository-architecture
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
---
```

The extended example should not be treated as mandatory for every object.

---

## Supporting File Example

A simple README or navigation file may use no front matter:

```markdown
# Training

This directory contains completed training records.
```

A supporting file may also use limited metadata when useful:

```yaml
---
title: Training Index
status: published
---
```

Supporting files do not require stable IDs unless they are promoted into managed Knowledge Objects.

---

## Validation Rules

A managed Knowledge Object is valid when:

1. YAML front matter begins on the first line.
2. The front-matter block has a closing delimiter.
3. Required fields are present.
4. The `id` is unique.
5. The `object_type` is recognized.
6. The `status` uses an approved lifecycle value.
7. The `title` is not empty.
8. YAML syntax is valid.

Warnings may be raised when:

- a recommended field is absent
- a title differs from the primary heading
- a canonical path does not match the file location
- a relationship references an unknown ID
- inconsistent capitalization is used
- an optional field contains an empty value

Warnings should not automatically prevent a file from being committed unless repository governance explicitly requires it.

---

## Migration Guidance

The repository contains existing Markdown files with varied metadata structures.

Migration should remain gradual.

Update metadata when:

- creating a new managed Knowledge Object
- materially revising an existing object
- converting an important file into a canonical reference
- resolving a retrieval or maintenance problem
- standardizing a high-value content family

Do not require immediate conversion of every historical file.

Existing metadata should be preserved when it remains useful and valid.

Fields should not be removed merely because they are not listed as universal metadata.

---

## Extending the Standard

A new metadata field may be introduced when it:

- supports a clear retrieval need
- improves governance
- enables useful automation
- describes information not already represented
- applies consistently to a defined object family

Before introducing a field, consider whether the requirement can be satisfied through:

- the document body
- an existing metadata field
- directory structure
- relationships
- tags

Avoid introducing overlapping fields with similar meanings.

---

## Summary

The Metadata Standard provides a small, flexible schema for managed Knowledge Objects.

Every managed object requires:

```yaml
id:
object_type:
title:
status:
```

Additional metadata should be used only when it improves understanding, retrieval, governance, or maintenance.

This approach provides consistency without requiring the entire repository to adopt a rigid or burdensome schema.