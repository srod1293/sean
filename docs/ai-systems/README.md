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

## Standardized systems

The [portfolio closeout](phase-4-priority-3-existing-ai-systems-standardization-portfolio-closeout-report.md) records ten repository-standardized systems. Each package describes its lifecycle and production deployment status.

- [YAML Markdown Instructions Converter](yaml-markdown-instructions-converter/README.md)
- [Career Development](career-development/README.md)
- [Question Enhancement Assistant](question-enhancement-assistant/README.md)
- [Research Assistant](research-assistant/README.md)
- [Prompt Assistant](prompt-assistant/README.md)
- [Prompt Analyzer](prompt-analyzer/README.md)
- [Meeting Recap](meeting-recap/README.md)
- [Professional Email](professional-email/README.md)
- [BK Pricing Email](bk-pricing-email/README.md)
- [BK Audit File](bk-audit-file/README.md)

## Historical delivery and standardization records

- [AI Artifact Framework completion report](phase-4-priority-1-ai-artifact-framework-completion-report.md)
- [Generic Repository Artifact Pipeline completion report](phase-4-priority-2-generic-repository-artifact-pipeline-completion-report.md)
- [YAML Markdown Instructions Converter alignment closeout](yaml-markdown-instructions-converter/phase-4-objective-2b-yaml-markdown-instructions-converter-completion-report.md)
- [Career Development standardization closeout](career-development/phase-4-priority-3-system-2-career-development-ai-system-standardization-completion-report.md)
- [Question Enhancement Assistant standardization closeout](question-enhancement-assistant/phase-4-priority-3-system-3-question-enhancement-assistant-standardization-completion-report.md)
- [Research Assistant standardization closeout](research-assistant/phase-4-priority-3-system-4-research-assistant-standardization-completion-report.md)
- [Prompt Assistant standardization closeout](prompt-assistant/phase-4-priority-3-system-5-prompt-assistant-standardization-completion-report.md)
- [Prompt Analyzer standardization closeout](prompt-analyzer/phase-4-priority-3-system-6-prompt-analyzer-standardization-completion-report.md)
- [Meeting Recap standardization closeout](meeting-recap/phase-4-priority-3-system-7-meeting-recap-standardization-completion-report.md)
- [Professional Email standardization closeout](professional-email/phase-4-priority-3-system-8-professional-email-standardization-completion-report.md)
- [BK Pricing Email standardization closeout](bk-pricing-email/phase-4-priority-3-system-9-bk-pricing-email-standardization-completion-report.md)
- [BK Audit File standardization closeout](bk-audit-file/phase-4-priority-3-system-10-bk-audit-file-standardization-completion-report.md)

## Navigation

- [AI System Specification Standard](ai-system-specification-standard.md)
