---
id: ARCH-README-NAVIGATION-STANDARD
object_type: architecture-standard
title: Repository README Navigation Standard
status: draft
owner: Repository Architecture
version: "0.1"
canonical_path: docs/architecture/09-readme-navigation-standard.md
relationships:
  extends:
    - ARCH-REPOSITORY-STANDARDS
  supports:
    - ARCH-RETRIEVAL-STRATEGY
    - ARCH-PLATFORM-ADAPTER-MODEL
  governed_by:
    - ARCH-GOVERNANCE-MODEL
---

# Repository README Navigation Standard

## 1. Purpose

This standard defines how README files should support navigation, orientation,
retrieval, and maintenance throughout the repository.

README files provide entry points for both human users and AI systems. They
should explain the purpose of a repository area, identify its most important
content, and direct users toward the appropriate next location.

A README is not intended to duplicate every file in its directory. Its primary
role is to provide context and navigation.

## 2. Scope

This standard applies to README files used as:

- repository entry points;
- architecture indexes;
- knowledge-area indexes;
- content-family indexes;
- tooling and implementation guides;
- directory-level navigation layers.

This standard does not require every directory to contain a README.

README files should be created only when they provide meaningful navigation,
context, retrieval, operating, or maintenance value.

## 3. Design Goals

Repository README files should:

1. Help users understand where they are.
2. Explain why the current repository area exists.
3. Identify authoritative starting points.
4. Direct users toward relevant files and child directories.
5. Support efficient AI retrieval and routing.
6. Reduce duplication across repository documentation.
7. Clarify maintenance and ownership expectations.
8. Remain concise enough to function as navigation documents.

## 4. Core Principle

> A README should exist because it improves understanding or navigation, not
> simply because a directory exists.

README files should summarize, orient, and route.

Detailed guidance should remain in its canonical source document and be linked
from the README rather than copied into it.

## 5. README Roles

### 5.1 Repository Entry Point

The root `README.md` introduces the repository as a whole.

It should explain:

- the repository's purpose;
- its intended audiences;
- its major content areas;
- recommended starting points;
- repository-wide operating expectations;
- contribution or maintenance guidance where applicable.

The root README should provide a high-level map rather than an exhaustive file
listing.

### 5.2 Architecture Index

An architecture README introduces an architecture collection or handbook.

It should:

- explain the purpose of the architecture;
- present the recommended reading sequence;
- identify the role of each architecture document;
- distinguish standards from implementation guidance;
- direct users toward governance and maintenance expectations.

### 5.3 Knowledge-Area Index

A knowledge-area README introduces a stable area of repository content.

Examples may include:

- AI platforms;
- career development;
- learning resources;
- operational knowledge;
- templates;
- tools.

It should explain:

- the area's purpose;
- its boundaries;
- the types of content it contains;
- its primary entry points;
- its relationship to other repository areas.

### 5.4 Content-Family Index

A content-family README organizes a recurring type of knowledge object.

Examples may include:

- applied-learning records;
- source notes;
- prompts;
- skills;
- templates;
- training records;
- reference documents.

It should explain:

- what belongs in the directory;
- naming and metadata expectations;
- how new objects should be created;
- how the content should be retrieved or applied;
- where related templates or standards are located.

### 5.5 Tool or Implementation Guide

A tooling README supports executable or operational repository components.

It should explain:

- the tool's purpose;
- prerequisites;
- installation or setup;
- expected inputs;
- execution instructions;
- generated outputs;
- troubleshooting guidance;
- maintenance considerations.

Tooling READMEs may be more operational than other README types, but they
should still avoid duplicating canonical technical documentation.

## 6. Required Sections

A maintained navigation README should normally include the following sections.

### 6.1 Purpose

Explain why the repository area exists and the value it provides.

### 6.2 Scope

Describe what belongs in the area.

When useful, also explain what does not belong there.

### 6.3 Contents

Identify important files and child directories.

The contents section should emphasize meaningful entry points rather than
attempt to reproduce the complete directory listing.

### 6.4 How to Use This Area

Explain:

- where a user or AI system should begin;
- which files are authoritative;
- how the content is expected to be applied;
- whether a recommended sequence or workflow exists.

### 6.5 Maintenance

Document:

- who is responsible for maintaining the area;
- when the README should be reviewed;
- which changes require navigation updates;
- whether any content is generated or should not be edited manually.

### 6.6 Related Areas

Link to relevant:

- parent areas;
- child areas;
- architecture standards;
- templates;
- related knowledge areas;
- tooling or implementation documentation.

## 7. Optional Sections

Optional sections should be added only when they provide meaningful value.

Examples include:

- prerequisites;
- naming conventions;
- metadata requirements;
- lifecycle guidance;
- contribution workflow;
- examples;
- troubleshooting;
- generated outputs;
- security considerations;
- privacy considerations;
- archival guidance.

A README should not include optional sections merely to satisfy a rigid
template.

## 8. Navigation Requirements

README navigation should:

- use repository-relative links;
- prefer stable canonical paths;
- identify authoritative entry points;
- avoid broken, speculative, or temporary links;
- distinguish maintained content from generated output;
- link to parent or adjacent areas when doing so improves orientation;
- avoid linking to every file when a smaller curated set is sufficient;
- use descriptive link text rather than ambiguous phrases such as "click here."

## 9. AI Retrieval Guidance

README files should help AI systems determine:

- the purpose of the current directory;
- the types of knowledge objects present;
- the most authoritative files;
- the expected retrieval or reading sequence;
- which content is generated, historical, draft, or operational;
- which related areas may contain supporting context;
- which files should be preferred over duplicative or derived material.

README language should be explicit and concrete.

Important content types and entry points should be named directly instead of
being implied.

## 10. README Creation Criteria

A README is generally required when a directory:

- is the repository root;
- represents a major repository entry point;
- contains an architecture handbook or standards collection;
- represents a stable knowledge area;
- contains several distinct child areas;
- contains a meaningful family of knowledge objects;
- contains executable tooling that requires operating guidance.

A README is generally recommended when a directory:

- contains several related Markdown documents;
- combines content files with child directories;
- has a distinct purpose that is not obvious from its name;
- requires naming, metadata, or contribution guidance;
- benefits from a clear retrieval sequence.

A README is generally unnecessary when a directory:

- is empty;
- contains only temporary or generated output;
- is a cache, dependency, or build directory;
- is a deep technical leaf fully explained by its parent;
- contains one or two self-explanatory files;
- has no independent navigation or maintenance need.

## 11. Duplication Control

README files should not reproduce complete sections from the documents they
index.

They should:

- summarize the area's purpose;
- identify important entry points;
- provide concise operating guidance;
- link to canonical source documents.

When detailed guidance already exists elsewhere, the README should link to
that source rather than create a competing version.

## 12. Metadata Guidance

README files that function as maintained knowledge objects should use the
repository metadata standard when appropriate.

Metadata may include:

- stable ID;
- object type;
- title;
- lifecycle status;
- owner;
- version;
- canonical path;
- relationships.

Not every operational or generated README requires front matter. The need for
metadata should be determined by the README's role, authority, and lifecycle.

## 13. Naming Guidance

Repository navigation files should normally be named:

```text
README.md