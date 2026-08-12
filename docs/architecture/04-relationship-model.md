---
title: Relationship Model
id: ARC-REL-001
object_type: standard
status: draft
owner: Repository Architecture
version: "1.2.0"
canonical_path: docs/architecture/04-relationship-model.md
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
    - ARC-MET-001
---

# Relationship Model

## Purpose

The Relationship Model defines how managed Knowledge Objects connect to one another within the repository.

Its purpose is to support:

- human navigation
- AI retrieval
- dependency awareness
- knowledge reuse
- document governance
- impact analysis
- traceability between related content

Relationships provide meaningful context beyond directory structure, filenames, and tags.

The model is intentionally lightweight. Relationships should be added only when they improve understanding, retrieval, navigation, or governance.

---

## Scope

This standard applies to relationships between managed Knowledge Objects as defined by the [Knowledge Object Model](02-knowledge-object-model.md).

Relationships may connect:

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

Supporting files are not required to declare relationships unless doing so provides clear value.

---

## Design Principles

### 1. Use Relationships Intentionally

A relationship should communicate something useful about how two Knowledge Objects are connected.

Do not add relationships merely because two files mention similar topics.

### 2. Reference Stable IDs

Relationships should use stable Knowledge Object IDs rather than file paths whenever possible.

Preferred:

```yaml
relationships:
  references:
    - ARC-MET-001
```

Avoid:

```yaml
relationships:
  references:
    - docs/architecture/03-metadata-standard.md
```

Stable IDs allow files to move without breaking the conceptual relationship.

### 3. Keep the Vocabulary Small

The repository should use a controlled set of relationship types.

New relationship types should be introduced only when the existing vocabulary cannot describe a recurring and meaningful connection.

### 4. Avoid Excessive Linking

Not every possible relationship needs to be recorded.

Capture relationships that improve:

- interpretation
- execution
- retrieval
- maintenance
- governance

### 5. Relationships Complement Links

Metadata relationships do not replace ordinary Markdown links.

Use:

- metadata relationships for structured repository connections
- Markdown links for reader navigation and contextual references

### 6. Support Progressive Adoption

Existing Knowledge Objects may gain relationships gradually when they are revised or promoted into canonical use.

The repository does not require every historical relationship to be documented immediately.

---

## Relationship Structure

Relationships are stored in YAML front matter under the `relationships` field.

```yaml
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
```

Each relationship type contains a list of stable Knowledge Object IDs.

Requirements:

- use lowercase relationship names
- use stable IDs as values
- represent values as YAML lists
- omit empty relationship types
- do not duplicate the same ID under the same relationship type

During the metadata migration compatibility period, this nested representation remains valid for existing architecture documents. An approved artifact-family standard may instead authorize flat relationship fields whose names and meanings match this model.

Validators may support both representations during transition. A single artifact must not express the same relationship in both nested and flat form, and existing nested relationships must not be converted automatically merely to achieve flatness.

### AI System Specification Family Fields

The AI System Specification family may use these approved flat relationship fields under the controlled dual model:

| Field | Direction | Expected target |
|---|---|---|
| `knowledge_dependencies` | From the AI System Specification to knowledge it depends on | Managed knowledge artifacts |
| `behavior_dependencies` | From the AI System Specification to reusable behavior it depends on | Managed behavior artifacts |
| `platform_adapters` | From the AI System Specification to adapters that implement it | Managed platform-adapter artifacts |
| `related_systems` | From the AI System Specification to meaningfully associated systems | Managed AI System Specifications |

Values must be stable managed-artifact IDs, not filenames or paths. Omit unresolved targets rather than inventing IDs. An artifact must not duplicate the same relationship through nested and flat representations. Platform adapters implement specifications but do not replace them.

The existing `supersedes` and `superseded_by` semantics govern replacement relationships for AI System Specifications. Family-scoped flat use of those names retains the direction and meaning defined by this model.

---

## Canonical Relationship Types

The repository uses the following foundational relationship types:

- `references`
- `governs`
- `implements`
- `extends`
- `derived_from`
- `supports`
- `related_to`
- `supersedes`
- `superseded_by`

These types provide enough flexibility for most repository needs without creating a complex knowledge graph.

---

## Relationship Definitions

### `references`

Indicates that one Knowledge Object relies on, cites, or uses another object for context.

```yaml
relationships:
  references:
    - ARC-KOM-001
    - ARC-MET-001
```

Use `references` when the current object:

- depends on terminology defined elsewhere
- cites another standard
- uses another object as background
- directs readers to a related authoritative source

This is the most general directional relationship.

Example:

```text
ARC-REL-001 references ARC-MET-001
```

This means the Relationship Model uses or relies on the Metadata Standard.

---

### `governs`

Indicates that one Knowledge Object establishes requirements, direction, or authority over another.

```yaml
relationships:
  governs:
    - ARC-MET-001
    - ARC-REL-001
```

Use `governs` when the source object:

- establishes policy
- defines architectural direction
- sets standards another object must follow
- provides authority for subordinate documents

Example:

```text
ARC-VIS-001 governs ARC-MET-001
```

This means the Platform Vision provides direction that the Metadata Standard must align with.

`governs` should be used carefully because it indicates authority, not merely relevance.

---

### `implements`

Indicates that one Knowledge Object puts another object’s requirements, framework, or design into practice.

```yaml
relationships:
  implements:
    - ARC-MET-001
```

Use `implements` when the current object:

- applies a standard
- operationalizes a framework
- provides a working instance of an architecture
- turns requirements into procedures or execution guidance

Example:

```text
A repository contribution guide implements ARC-MET-001.
```

The relationship is directional:

```text
Implementation object → implemented standard
```

---

### `extends`

Indicates that one Knowledge Object adds detail, capability, or specialization to another without replacing it.

```yaml
relationships:
  extends:
    - ARC-KOM-001
```

Use `extends` when the current object:

- adds specialized rules
- defines a narrower domain model
- adds optional capabilities
- expands an existing framework

Example:

```text
A prompt-specific metadata standard extends ARC-MET-001.
```

The original object remains valid and authoritative.

---

### `derived_from`

Indicates that one Knowledge Object was materially created from another source.

```yaml
relationships:
  derived_from:
    - SRC-014
```

Use `derived_from` when the current object:

- was synthesized from source material
- was created from a meeting record
- was developed from a training resource
- substantially transforms another Knowledge Object

Example:

```text
A learning record may be derived from a source note.
```

Do not use `derived_from` merely because one document inspired another in a general way.

---

### `supports`

Indicates that one Knowledge Object provides evidence, guidance, resources, or operational assistance to another.

```yaml
relationships:
  supports:
    - FRM-002
```

Use `supports` when the current object:

- provides implementation guidance
- supplies examples or evidence
- offers reusable assets
- helps another object function effectively

Example:

```text
A reusable template may support a framework.
```

This relationship is broader and less authoritative than `implements`.

---

### `related_to`

Indicates a meaningful association that is not accurately described by another canonical relationship.

```yaml
relationships:
  related_to:
    - GDE-004
```

Use `related_to` sparingly.

Appropriate uses include:

- complementary topics
- parallel processes
- adjacent knowledge areas
- objects commonly used together

Do not use `related_to` as a substitute for choosing a more precise relationship.

Because `related_to` is conceptually symmetrical, both objects may declare the relationship when useful, but reciprocal declarations are not mandatory.

---

### `supersedes`

Indicates that the current Knowledge Object replaces an older object.

```yaml
relationships:
  supersedes:
    - ARC-MET-000
```

Use `supersedes` when:

- a newer standard replaces an older standard
- a revised canonical object replaces a deprecated version
- readers should use the current object instead of the referenced object

The superseded object should normally be marked:

```yaml
status: archived
```

It should also declare the reciprocal relationship when practical:

```yaml
relationships:
  superseded_by:
    - ARC-MET-001
```

---

### `superseded_by`

Indicates that the current Knowledge Object has been replaced by another object.

```yaml
relationships:
  superseded_by:
    - ARC-MET-001
```

Use this relationship primarily on archived or deprecated objects.

It helps readers and retrieval systems locate the current authoritative replacement.

---

## Directionality

Most relationships are directional.

For example:

```text
ARC-VIS-001 governs ARC-KOM-001
```

does not mean:

```text
ARC-KOM-001 governs ARC-VIS-001
```

The object declaring the relationship is the source.

The referenced ID is the target.

```yaml
# Source object
id: ARC-VIS-001

relationships:
  governs:
    - ARC-KOM-001
```

This should be interpreted as:

```text
ARC-VIS-001 → governs → ARC-KOM-001
```

---

## Reciprocal Relationships

Some relationships have natural reciprocal forms.

| Source relationship | Reciprocal interpretation |
|---|---|
| `governs` | is governed by |
| `implements` | is implemented by |
| `extends` | is extended by |
| `derived_from` | is a source for |
| `supports` | is supported by |
| `supersedes` | `superseded_by` |
| `superseded_by` | `supersedes` |
| `related_to` | `related_to` |

The repository does not require every reciprocal relationship to be recorded.

Avoid duplicating relationships unless the reciprocal entry improves:

- navigation
- discovery
- governance
- impact analysis

The explicit reciprocal pair `supersedes` and `superseded_by` is strongly recommended because it helps users move between historical and current content.

---

## Relationship Selection Guide

Use the following questions when selecting a relationship.

### Does the current object rely on another object for context?

Use:

```yaml
references:
```

### Does the current object establish authority or requirements for another?

Use:

```yaml
governs:
```

### Does the current object put another object into practice?

Use:

```yaml
implements:
```

### Does the current object add specialization or detail?

Use:

```yaml
extends:
```

### Was the current object materially created from another object?

Use:

```yaml
derived_from:
```

### Does the current object provide guidance, evidence, or resources?

Use:

```yaml
supports:
```

### Is the connection meaningful but not otherwise defined?

Use:

```yaml
related_to:
```

### Does the current object replace an older object?

Use:

```yaml
supersedes:
```

### Has the current object been replaced?

Use:

```yaml
superseded_by:
```

---

## Examples

### Architecture Standard

```yaml
---
title: Relationship Model
id: ARC-REL-001
object_type: standard
status: draft
relationships:
  references:
    - ARC-VIS-001
    - ARC-KOM-001
    - ARC-MET-001
---
```

---

### Implementation Guide

```yaml
---
title: Repository Contribution Guide
id: GDE-REP-001
object_type: guide
status: published
relationships:
  implements:
    - ARC-MET-001
    - ARC-REL-001
  references:
    - ARC-REP-001
---
```

---

### Learning Record Derived from a Source

```yaml
---
title: Applied Learning from AI Workflow Design
id: LRN-AI-014
object_type: learning-record
status: published
relationships:
  derived_from:
    - SRC-AI-014
  related_to:
    - FRM-AI-003
---
```

---

### Template Supporting a Framework

```yaml
---
title: Strategic Execution Plan Template
id: TMP-STR-002
object_type: template
status: published
relationships:
  supports:
    - FRM-STR-001
---
```

---

### Replacement Standard

New object:

```yaml
---
title: Illustrative Workflow Standard
id: EX-STD-002
object_type: standard
status: approved
relationships:
  supersedes:
    - EX-STD-001
---
```

Previous object:

```yaml
---
title: Illustrative Legacy Process Standard
id: EX-STD-001
object_type: standard
status: archived
relationships:
  superseded_by:
    - EX-STD-002
---
```

Stable IDs should normally remain unchanged during routine revisions.

A new ID should be created only when the replacement is materially distinct enough to be treated as a separate Knowledge Object.

---

## Markdown Links and Relationships

Structured metadata and Markdown links serve different purposes.

A metadata relationship provides machine-readable context:

```yaml
relationships:
  references:
    - ARC-MET-001
```

A Markdown link provides reader navigation:

```markdown
See the [Metadata Standard](03-metadata-standard.md).
```

Important documents may use both.

Use Markdown links when:

- the reader needs immediate navigation
- the linked object is discussed in the body
- the relationship requires explanation

Use metadata relationships when:

- the connection should be discoverable structurally
- AI retrieval should recognize the association
- the relationship supports governance or impact analysis

---

## Relationship Validation

A relationship is valid when:

1. The relationship type is recognized.
2. The target uses a valid stable ID.
3. The target ID exists within the repository.
4. The source does not reference itself without a clear reason.
5. The same target is not duplicated under the same relationship type.
6. The relationship accurately describes the connection.
7. Archived objects identify replacements when applicable.

Validation warnings may be raised when:

- the target ID cannot be found
- a reciprocal replacement relationship is missing
- `related_to` is used where a more precise relationship may apply
- a relationship references a supporting file without a stable ID
- circular governance relationships exist
- an object declares excessive relationships without clear value

Warnings should support review rather than automatically block commits unless governance rules explicitly require enforcement.

---

## Circular Relationships

Some circular relationships are reasonable.

For example:

```text
Object A related_to Object B
Object B related_to Object A
```

Other circular structures may indicate a design problem.

Avoid cycles such as:

```text
Object A governs Object B
Object B governs Object A
```

unless the architecture explicitly defines shared authority.

Similarly, avoid unclear dependency chains where objects repeatedly implement or extend one another without a clear foundational source.

---

## Relationship Maintenance

Relationships should be reviewed when:

- a Knowledge Object moves
- an object is archived
- a replacement object is introduced
- a standard materially changes
- a referenced object is deleted
- an object becomes canonical
- repository restructuring changes conceptual dependencies

Moving a file should not require relationship changes when stable IDs are used.

Deleting a managed Knowledge Object requires checking for inbound references before removal.

---

## Inbound and Outbound Relationships

A relationship declared by the current object is an outbound relationship.

Example:

```text
ARC-REL-001 references ARC-MET-001
```

For `ARC-REL-001`, this is outbound.

For `ARC-MET-001`, the same connection is inbound.

The repository may eventually generate indexes showing:

- objects referenced by the current object
- objects that reference the current object
- objects governed by a standard
- objects derived from a source
- archived objects and their replacements

Inbound relationships do not need to be manually duplicated in every target object.

They may be discovered through repository indexing or automated analysis.

---

## Migration Guidance

Relationship adoption should remain gradual.

Add relationships when:

- creating a new managed Knowledge Object
- materially revising an existing object
- promoting content to canonical status
- establishing governance between documents
- documenting replacement or archival
- improving retrieval for high-value content
- connecting source material to derived outputs

Do not attempt to document every historical relationship at once.

Begin with high-value relationships among:

- architecture standards
- canonical frameworks
- reusable prompts
- templates
- source notes
- learning records
- operational guides

---

## Extending the Relationship Vocabulary

A new relationship type may be introduced when:

- it represents a recurring connection
- existing types cannot describe it accurately
- it improves retrieval or governance
- its direction and meaning can be clearly defined
- it can be applied consistently

Before adding a new type, determine whether one of these is sufficient:

- `references`
- `governs`
- `implements`
- `extends`
- `derived_from`
- `supports`
- `related_to`
- `supersedes`
- `superseded_by`

Topic similarity alone is not sufficient justification for a new relationship type.

Proposed additions should be documented in this standard before broad use.

---

## Summary

The Relationship Model provides a lightweight way to connect managed Knowledge Objects.

The foundational relationship types are:

```yaml
references:
governs:
implements:
extends:
derived_from:
supports:
related_to:
supersedes:
superseded_by:
```

Relationships should:

- use stable IDs
- communicate meaningful connections
- remain limited and intentional
- complement Markdown links
- support retrieval, navigation, governance, and maintenance

The objective is not to build a complex knowledge graph.

The objective is to make important relationships visible, stable, and useful.

---

## Revision History

| Version | Status | Summary |
|---|---|---|
| `"1.1.0"` | `draft` | Established the controlled relationship vocabulary and transitional dual representation model. |
| `"1.2.0"` | `draft` | Added family-scoped flat relationship fields for AI System Specifications without changing the foundational vocabulary or nested model. |
