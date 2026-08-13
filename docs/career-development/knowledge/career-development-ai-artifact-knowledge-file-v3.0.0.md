---
title: Career Development AI Artifact Knowledge File
id:
object_type: reference
status: draft
owner: Repository Architecture
version: "3.0.0"
domain: career-development
canonical_path: docs/career-development/knowledge/career-development-ai-artifact-knowledge-file-v3.0.0.md
---

# Career Development AI Artifact Knowledge File

## 1. Purpose

This Knowledge File is the Career Development reference implementation for the AI Artifact Framework.

It records reusable Career Development domain knowledge needed by career-development AI systems and behaviors. It preserves durable knowledge from the existing Career Development implementation while separating that knowledge from executable workflow behavior.

This file represents what the Career Development AI system knows.

## 2. Source Basis

This reference implementation is based on existing tracked repository precedent:

- `docs/career-development/knowledge/career-development-log-knowledge-file-v2.2.md`
- `docs/career-development/knowledge/README.md`
- `docs/career-development/behavior/README.md`
- `docs/career-development/README.md`
- `docs/ai-systems/career-development/career-development-ai-system-specification-v1.0.0.md`
- `docs/ai-systems/ai-artifact-framework-specification-v1.0.0.md`
- `docs/ai-systems/knowledge-file-specification-v1.0.0.md`

Historical files remain preserved. This file does not overwrite the v2.2 knowledge file.

## 3. Authority and Boundaries

The Metadata Standard (`ARC-MET-001`) governs repository metadata.

The Career Development AI System Specification governs system-level behavior and responsibilities.

This Knowledge File provides durable domain context. It does not define publication workflow, approval controls, wrapper behavior, repository mutation, or platform-specific adapter mechanics.

## 4. Domain Context

Career Development artifacts help document professional learning, skills, certifications, applied learning, goals, portfolio evidence, resume evidence, interview evidence, and performance-review support.

The domain emphasizes:

- source fidelity;
- evidence boundaries;
- practical career relevance;
- reusable skills evidence;
- privacy and sensitive-information restraint;
- repository readability; and
- durable documentation that can be reviewed later.

## 5. Core Artifact Families

Career Development work currently uses these durable artifact concepts:

| Artifact concept | Purpose |
|---|---|
| Training record | Documents a learning event or lesson. |
| Certification record | Documents a confirmed certification or credential. |
| Applied-learning record | Documents confirmed professional application of learning. |
| Source note | Preserves approved supporting source material when retention is justified. |
| Skills index | Organizes skills supported by repository evidence. |
| Development plan | Tracks goals, progress, and opportunities. |
| Knowledge file | Stores reusable reference knowledge. |
| Behavioral file | Stores reusable assistant workflow behavior. |

## 6. Evidence Categories

Career Development content should distinguish:

- **Source-supported content**: directly supported by accessible evidence.
- **Interpretation**: reasoned analysis derived from supported evidence.
- **Suggested application**: possible future use, not completed work.
- **Suggested reflection**: a prompt for the user, not the user's stated reaction.
- **Confirmed application**: professional use that is explicitly supported.

Suggestions must not be presented as achievements, experience, proficiency, or completed work.

## 7. Durable Knowledge Principles

Career Development AI artifacts should preserve these durable principles:

- Do not infer inaccessible source content.
- Do not invent dates, providers, instructors, credentials, outcomes, tools, reactions, URLs, accomplishments, or quotations.
- Keep source-supported evidence separate from interpretation.
- Omit empty or misleading sections.
- Sanitize sensitive or confidential information before durable storage.
- Do not store original transcripts by default.
- Use repository-compatible YAML Markdown when producing managed artifacts.
- Treat repository-compatible formatting as distinct from repository-validated status.

## 8. Common Content Areas

Career Development artifacts may address:

- learning objectives;
- key concepts;
- detailed lesson notes;
- tools and technologies;
- skills learned or strengthened;
- certifications or credentials;
- career relevance;
- future role relevance;
- resume and interview evidence;
- portfolio opportunities;
- performance-review evidence;
- suggested applications;
- development goals;
- knowledge gaps; and
- recommended next steps.

Not every artifact needs every area. Empty or unsupported sections should be omitted.

## 9. Privacy and Sensitive Information

Career Development artifacts must avoid durable storage of:

- passwords;
- tokens;
- API keys;
- credentials;
- private keys;
- connection strings;
- customer-identifying information;
- private employee information;
- confidential project details;
- proprietary code;
- nonpublic pricing or financial information;
- internal-only URLs;
- protected training materials; and
- contractually or legally restricted information.

When sensitive information is present, identify the category without repeating the sensitive value and use sanitized replacements.

## 10. Repository Context

Existing Career Development packaging uses:

```text
docs/career-development/knowledge/
docs/career-development/behavior/
docs/career-development/training/
docs/career-development/certifications/
docs/career-development/applied-learning/
docs/career-development/source-notes/
docs/ai-systems/career-development/
```

The `knowledge/` and `behavior/` directories support Career Development AI systems but do not replace training, certification, applied-learning, source-note, or index structures.

## 11. Relationship to Behavioral File

The paired Behavioral File applies this knowledge through repeatable workflows.

This Knowledge File supplies concepts, domain context, evidence categories, privacy principles, artifact concepts, and repository context. The Behavioral File defines how an AI system acts on that knowledge.

Because governed stable IDs for this reference pair are unresolved, composition is demonstrated through prose rather than dependency metadata.

## 12. Relationship to AI System Specification

The Career Development AI System Specification defines authoritative system-level behavior and responsibilities.

This Knowledge File supports that system with durable knowledge. It does not override the specification, publication controls, or repository governance.

## 13. Maintenance Notes

Update this Knowledge File when durable Career Development domain knowledge changes materially.

Do not add workflow steps, tool-specific execution, approval mechanics, or publication controls here. Those belong in the paired Behavioral File or another governed behavior artifact.

## 14. Final Rule

This file preserves what the Career Development AI system knows. It should remain durable, source-disciplined, privacy-conscious, and reusable across behavior implementations.
