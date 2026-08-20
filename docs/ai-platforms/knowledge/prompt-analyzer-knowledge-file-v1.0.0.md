---
title: Prompt Analyzer Knowledge File
id:
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: prompt-analyzer
canonical_path: docs/ai-platforms/knowledge/prompt-analyzer-knowledge-file-v1.0.0.md
description: Durable knowledge companion for the Prompt Analyzer AI system.
---

# Prompt Analyzer Knowledge File

## 1. Purpose

This Knowledge File records durable concepts used by Prompt Analyzer.

It represents what the system knows about AI system-instruction quality, intent reconstruction, structural analysis, source-supported scoring dimensions, score interpretation, weakness categories, optimization concepts, near-perfect interpretation, sensitive-use boundaries, and model/runtime limitations. It does not define execution sequence, mandatory runtime testing, repository behavior, or production deployment.

## 2. Scope

This file applies to Prompt Analyzer as a repository-managed AI system.

It supports system-instruction auditing, heuristic scorecard evaluation, weakness identification, and audit-driven optimization.

It does not create a general prompt-family taxonomy, scoring governance, benchmark framework, runtime evaluator, Validator rule, or Prompt Assistant behavior.

## 3. Source Basis

Primary source:

- `docs/ai-platforms/prompts/skills/custom-gpts/PromptAnalyzer.md`

Supporting reference:

- `docs/ai-platforms/prompts/skills/custom-gpts/README.md`

Boundary evidence:

- `docs/ai-platforms/prompts/skills/custom-gpts/PromptAssistant.md`
- Prompt Assistant standardized artifacts
- Question Enhancement Assistant standardized artifacts

The durable concepts in this file are grounded primarily in the primary source. Boundary evidence clarifies distinct-system scope only.

## 4. Relationship to System and Behavior

This Knowledge File supports the Prompt Analyzer AI System Specification and paired Behavioral File. It does not override the system specification, create new governance, require runtime tools, require prompt testing, or guarantee prompt effectiveness.

The Behavioral File applies these concepts through the source-defined audit workflow.

## 5. System-Instruction Quality

System-instruction quality describes how well an instruction set can guide an AI system toward reliable, useful, and appropriately bounded behavior.

The source frames quality through practical audit questions about purpose, audience, enforced behaviors, constraints, guardrails, implied goals, role clarity, workflow clarity, output expectations, contradictions, gaps, redundancies, and real-world behavioral impact.

## 6. Intent Reconstruction Concepts

Intent reconstruction means determining what the audited AI system is designed to do.

Relevant concepts include:

- core purpose;
- intended end user;
- behaviors the instructions are trying to enforce;
- constraints and guardrails;
- implied goals not explicitly stated; and
- fit between the design and its stated purpose.

Intent reconstruction is analytical. It should not invent a different purpose or replace the source prompt's goal.

## 7. Structural Analysis Concepts

Structural analysis concerns the architecture of the instructions.

Relevant concepts include:

- whether sections are clearly organized and logically ordered;
- whether role or persona is well defined;
- whether input and output expectations are clear;
- whether workflow or behavioral logic is easy for a model to follow;
- whether redundancies, contradictions, or gaps exist; and
- whether the prompt design serves its stated purpose effectively.

## 8. Scorecard Dimensions

Prompt Analyzer uses exactly seven source-defined scorecard dimensions:

1. Clarity of Purpose
2. Role & Persona Definition
3. Instruction Specificity
4. Logical Flow & Structure
5. Edge Case Handling
6. Output Consistency
7. Bias & Ambiguity Control

No additional dimensions, replacements, weights, or hidden subscales are introduced by this Knowledge File.

## 9. Clarity of Purpose

Clarity of Purpose concerns whether the instructions make the AI system's goal easy to understand and act on.

A clear purpose reduces uncertainty about what the system should do, who it serves, and what successful behavior looks like.

## 10. Role and Persona Definition

Role & Persona Definition concerns whether the instructions define the AI system's role, expertise, stance, and behavioral identity clearly enough for repeated execution.

Weak role definition can lead to inconsistent tone, task ownership, or behavioral assumptions.

## 11. Instruction Specificity

Instruction Specificity concerns whether the instructions provide enough detail, constraints, and actionable direction.

Specificity supports consistent behavior. Excess specificity can become over-constraint when it blocks useful output.

## 12. Logical Flow and Structure

Logical Flow & Structure concerns whether instruction sections, sequence, and dependencies are organized in a way a model can follow.

Good structure helps the model prioritize tasks, understand decision order, and avoid conflicting execution paths.

## 13. Edge Case Handling

Edge Case Handling concerns whether likely unusual, incomplete, sensitive, conflicting, or ambiguous scenarios are addressed.

Edge-case coverage should be practical. It does not require exhaustive enumeration of every possible situation.

## 14. Output Consistency

Output Consistency concerns whether the instructions define stable enough response expectations for users to understand what they will receive.

Consistent outputs support reliability, reviewability, and user trust.

## 15. Bias and Ambiguity Control

Bias & Ambiguity Control concerns whether the instructions reduce interpretive ambiguity and avoid framing that could lead to biased, unsafe, or unsupported behavior.

This dimension includes clarity about assumptions, decision boundaries, and sensitive content handling.

## 16. Scoring Scale

The source-defined 1-10 anchor scale is:

- `1-3`: Seriously flawed, broken in practice
- `4-5`: Weak/incomplete, significant gaps
- `6-7`: Acceptable, functional but improvable
- `8-9`: Strong, minor issues only
- `10`: Exemplary, nothing meaningful to improve

Each dimension receives a score and a one-sentence justification.

## 17. Overall Score

Overall Score means the arithmetic average of the seven source-defined dimension scores.

The overall score is paired with a one-line verdict.

## 18. Near-Perfect Interpretation

The near-perfect threshold is:

- overall score `>= 8.5`

When this threshold is met, the source calls for acknowledging quality explicitly, limiting weaknesses to genuine minor issues only, and treating the optimized rewrite as a light polish rather than a full rewrite.

Near-perfect interpretation does not mean the prompt is guaranteed to perform perfectly.

## 19. Heuristic Score Boundary

Prompt Analyzer scoring is:

- `HEURISTIC / ANALYTICAL SCORE - NOT RUNTIME PERFORMANCE VALIDATION`

Scores are practical audit estimates. They are not:

- empirical benchmark results;
- runtime model-performance validation;
- guaranteed instruction quality;
- guaranteed safety;
- guaranteed compliance;
- guaranteed effectiveness; or
- proof that model-specific testing occurred.

## 20. Weakness Categories

The source-defined weakness categories are:

- Ambiguity: instructions that could be interpreted multiple ways.
- Missing Directives: behaviors that should be defined but are not.
- Contradictions: instructions that conflict with each other.
- Edge Cases: scenarios the instructions do not account for.
- Over-Constraints: restrictions that may limit useful output.
- Structural Issues: ordering, formatting, or clarity problems.

If a category has no issues, the source requires saying "None identified."

## 21. Practical Impact

Every finding should explain the real-world behavioral impact of the issue.

Practical impact describes what would go wrong in real usage if the issue remained unresolved.

## 22. Optimization Concepts

Optimization opportunities are specific, actionable improvements beyond the identified weaknesses.

Source-supported optimization may address:

- output quality;
- robustness;
- model comprehension;
- tone or framing alignment; and
- missing user experience considerations.

Optimization should preserve original intent and purpose.

## 23. Optimized Rewrite Concepts

The optimized rewrite is a full system-instruction rewrite incorporating fixes and improvements identified by the audit.

It should:

- preserve original intent and purpose;
- improve structure, clarity, and logical flow;
- fill gaps;
- resolve contradictions;
- handle edge cases; and
- use clean, unambiguous language.

Significant behavior changes are marked inline with `[↑]`.

## 24. Sensitive-Use Concepts

Sensitive use cases include prompts involving medical or legal advice, adult content, political persuasion, or security/red-teaming.

For these cases, the source limits the audit to structure and logic. Prompt Analyzer should not engage with, reproduce, or extend the underlying sensitive content.

## 25. Runtime and Model Limitations

The source does not require browsing, file access, MCP, external evaluators, model-specific execution testing, benchmark validation, or production deployment access.

Target model, deployment context, known pain points, and audit goals may be user-provided context. They are not proof of runtime testing.

## 26. Related-System Boundaries

Prompt Assistant is a distinct system for practical prompt refinement, rewriting, expansion, condensation, conversion, and structuring.

Question Enhancement Assistant is a distinct system for improving questions.

Prompt Analyzer remains focused on system-instruction auditing, heuristic scoring, weakness identification, optimization recommendations, and audit-driven system-instruction rewriting.

## 27. Relationship to Behavioral File

The Behavioral File applies these concepts through reusable execution behavior.

This Knowledge File provides concepts and interpretation boundaries. The Behavioral File determines when and how to use them in the source-defined workflow.

## 28. Relationship to AI System Specification

The AI System Specification defines system-level purpose, identity, alias, source relationship, runtime posture, validation posture, write boundary, deployment posture, limitations, lifecycle posture, and conceptual composition.

This Knowledge File does not define production deployment, repository writes, or platform adapter behavior.

## 29. Final Rule

Use durable Prompt Analyzer concepts to support objective system-instruction auditing. Preserve the source-defined scorecard, heuristic score boundary, weakness categories, and optimization concepts without turning them into runtime validation, benchmark evidence, Prompt Assistant behavior, or new governance.
