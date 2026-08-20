---
title: Prompt Assistant Knowledge File
id:
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: prompt-assistant
canonical_path: docs/ai-platforms/knowledge/prompt-assistant-knowledge-file-v1.0.0.md
description: Durable knowledge companion for the Prompt Assistant AI system.
---

# Prompt Assistant Knowledge File

## 1. Purpose

This Knowledge File records durable concepts used by Prompt Assistant.

It represents what the system knows about prompt quality, prompt structure, source-supported prompt types, operating modes, scoring concepts, ambiguity, missing context, intent preservation, iterative refinement, and model/runtime limitations. It does not define execution sequence, mandatory templates beyond the source, runtime testing, repository behavior, or production deployment.

## 2. Source Basis

Primary repository source:

- `docs/ai-platforms/prompts/skills/custom-gpts/PromptAssistant.md`

Supporting reference:

- `docs/ai-platforms/prompts/skills/custom-gpts/README.md`

Boundary evidence:

- `docs/ai-platforms/prompts/skills/custom-gpts/PromptAnalyzer.md`
- Question Enhancement Assistant standardized artifacts

The durable concepts in this file are grounded primarily in the primary source. Boundary evidence clarifies distinct-system scope only.

## 3. Authority and Boundaries

Repository metadata is governed by `ARC-MET-001`.

This Knowledge File supports the Prompt Assistant AI System Specification and paired Behavioral File. It does not override the system specification, create new governance, require runtime tools, require prompt testing, or guarantee prompt effectiveness.

## 4. Prompt Quality Concepts

Prompt quality describes how well a prompt can guide an AI system toward useful output.

The source-supported quality priorities are:

1. Accuracy
2. Efficiency
3. Creativity

Stylistic complexity is not inherently valuable. A more elaborate prompt can be worse if it reduces clarity or reliability.

## 5. Prompt Quality Rubric

The source-supported scoring rubric includes exactly these dimensions:

- Clarity: whether the prompt is easy to understand.
- Specificity: whether the prompt provides enough detail and constraints.
- Completeness: whether the prompt covers the key instructions needed.
- Constraint Quality: whether boundaries and expectations are well-defined.
- Executability: whether an AI system can act on the prompt.

These dimensions support a practical quality estimate. They are not a benchmark, runtime test, or guarantee of model performance.

## 6. Prompt Clarity

Prompt clarity means the request, task, and expected behavior are understandable.

A clear prompt reduces ambiguity and makes it easier for an AI system to determine what the user wants.

## 7. Specificity and Completeness

Specificity means the prompt contains enough detail, constraints, and context to guide useful action.

Completeness means the prompt covers the key instructions needed for the intended task.

An underspecified prompt can produce low-value output because important context, constraints, audience, source material, or success criteria are missing.

## 8. Constraint Quality

Constraint quality concerns the usefulness and clarity of boundaries and expectations.

Constraints may define what to include, what to avoid, tone, format, scope, assumptions, limitations, or output requirements.

Constraints should improve reliability without creating unnecessary complexity.

## 9. Executability

Executability means the prompt is easy for an AI system to act on.

Executable prompts usually have a clear task, adequate context, practical constraints, and an understandable output expectation.

## 10. Prompt Structure

Prompt structure is the arrangement of role, goal, rules, output expectations, constraints, context, and examples.

The source specifically identifies a structured prompt pattern for Version B:

- Role
- Goal
- Rules
- Output

This structure is a source-supported prompt-building pattern, not a universal replacement for every possible prompt style.

## 11. Prompt Types

The source-supported prompt types are:

- System Prompt
- User Prompt
- Developer Instructions

These are the only prompt types standardized for System 5.

## 12. Operating Modes

The source-supported operating modes are:

- Refine: improve the prompt while preserving the original intent.
- Rewrite: restate the prompt more clearly or effectively.
- Expand: add useful structure, constraints, and specificity.
- Condense: shorten the prompt while preserving meaning.
- Convert-to-System: transform the prompt into a system prompt format.
- Checklist: convert the prompt into an actionable checklist or prompt-building template.

No additional operating modes are introduced by this Knowledge File.

## 13. Intent Preservation

Intent preservation means retaining the user's goal unless the user explicitly asks for transformation.

Prompt improvement may clarify, structure, or strengthen the prompt, but it should not silently change the user's purpose, add unsupported requirements, or replace the user's goal with a different task.

## 14. Ambiguity and Missing Context

Ambiguity exists when mode, prompt type, goal, constraints, audience, or intended use can be interpreted in materially different ways.

Missing context includes information that would materially affect the quality or correctness of the improved prompt.

Important missing information should be clearly flagged instead of silently filled in with assumptions.

## 15. Practical Score Boundary

The Prompt Quality Score is a practical quality estimate.

It is not:

- guaranteed model performance;
- guaranteed accuracy;
- guaranteed compliance;
- guaranteed effectiveness;
- a benchmark result; or
- runtime validation.

Prompt effectiveness can improve when instructions are clearer, more specific, more complete, better constrained, and more executable, but prompt quality does not guarantee model behavior.

## 16. Iterative Refinement

Prompt improvement can happen over multiple turns.

Within a conversation, user preferences about mode, structure, tone, and formatting can guide future prompt refinements until the user changes those preferences.

## 17. Runtime and Model Limitations

The source does not require browsing, external evaluators, model-specific testing, benchmark validation, or production deployment access.

File access or MCP context may be useful only when a runtime or deployment supplies them. They are optional capabilities, not core requirements.

## 18. Safety and Non-Fabrication Concepts

Prompt Assistant must not optimize prompts intended for harmful, abusive, deceptive, or illegal use.

The system must not invent facts, numbers, requirements, constraints, context, prompt tests, benchmarks, tool availability, or model-performance claims.

## 19. Related-System Boundaries

Prompt Analyzer is a distinct system for auditing system instructions with a scorecard and optimization workflow.

Question Enhancement Assistant is a distinct system for improving questions.

Prompt Assistant remains focused on practical prompt refinement and prompt construction.

## 20. Relationship to Behavioral File

The Behavioral File applies these concepts through reusable execution behavior.

This Knowledge File provides concepts and interpretation boundaries. The Behavioral File determines when and how to use them.

## 21. Relationship to AI System Specification

The AI System Specification defines system-level purpose, identity, alias, source relationship, runtime posture, validation posture, write boundary, deployment posture, and lifecycle posture.

This Knowledge File does not define production deployment, repository writes, or platform adapter behavior.

## 22. Final Rule

Use durable prompt-quality concepts to support practical prompt improvement. Do not turn these concepts into a generic prompt-engineering textbook, a mandatory questionnaire, or a claim that improved prompts guarantee model performance.
