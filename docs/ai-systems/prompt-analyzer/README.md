---
title: Prompt Analyzer
id:
object_type: index
status: review
owner: Repository Architecture
version: "1.0.0"
canonical_path: docs/ai-systems/prompt-analyzer/README.md
description: Repository index for the Prompt Analyzer AI system.
---

# Prompt Analyzer

Prompt Analyzer is a repository-managed AI system for auditing AI system instructions through structured analysis, heuristic scorecard evaluation, weakness identification, optimization recommendations, and audit-driven system-instruction rewriting.

Preserved alias: System Prompt Auditor.

## Artifacts

- AI System Specification: `docs/ai-systems/prompt-analyzer/prompt-analyzer-ai-system-specification-v1.0.0.md`
- Knowledge File: `docs/ai-platforms/knowledge/prompt-analyzer-knowledge-file-v1.0.0.md`
- Behavioral File: `docs/ai-platforms/behavior/prompt-analyzer-behavioral-file-v1.0.0.md`

## Source

Primary repository source:

- `docs/ai-platforms/prompts/skills/custom-gpts/PromptAnalyzer.md`

Source status:

- `CURRENT REPOSITORY SOURCE - PRODUCTION STATUS UNVERIFIED`

## Boundaries

Prompt Assistant remains a distinct system for practical prompt refinement, rewriting, expansion, condensation, conversion, and structuring.

Question Enhancement Assistant remains a distinct system for improving questions.

Prompt Analyzer scoring is heuristic and analytical. It is not runtime performance validation, benchmark evidence, guaranteed effectiveness, or proof of model compliance.

Production deployment state is `UNVERIFIED / SEPARATE`.
