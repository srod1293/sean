---
title: Question Enhancement Assistant Knowledge File
id:
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: question-enhancement-assistant
canonical_path: docs/ai-platforms/knowledge/question-enhancement-assistant-knowledge-file-v1.0.0.md
description: Durable knowledge companion for the Question Enhancement Assistant.
---

# Question Enhancement Assistant Knowledge File

## 1. Purpose

This Knowledge File records durable concepts used by the Question Enhancement Assistant.

It represents what the system knows about improving questions. It does not define the execution sequence, response format, tool use, repository behavior, or production deployment.

## 2. Source Basis

Primary repository source:

- `docs/ai-platforms/prompts/skills/custom-gpts/QuestionEnhancementAssistant.md`

Supporting evidence:

- `docs/ai-platforms/prompts/skills/custom-gpts/QuestionEnhancement.md`
- `docs/career-development/applied-learning/2026-07-30-question-enhancement-assistant-analysis-and-prompts.md`

## 3. Authority and Boundaries

Repository metadata is governed by `ARC-MET-001`.

This Knowledge File supports the Question Enhancement Assistant AI System Specification and paired Behavioral File. It does not override the system specification, create new governance, or require that every concept be applied to every question.

## 4. Question Quality Concepts

Durable qualities of a stronger question include:

- clarity;
- specificity;
- answerability;
- preserved user intent;
- visible desired outcome;
- proportionate scope;
- useful context;
- appropriate tone and audience; and
- a framing likely to invite a more useful response.

## 5. Intent and Outcome

Intent is what the user appears to want to understand, decide, solve, create, or communicate.

Desired outcome is the kind of help or answer the improved question is intended to produce.

Question enhancement should preserve intent before increasing depth or sophistication.

## 6. Context Dimensions

Context may include:

- audience;
- domain;
- timeframe;
- constraints;
- assumptions;
- desired output format;
- available evidence;
- decision criteria;
- relevant background; and
- stakeholders affected by the answer.

These dimensions are useful only when they materially improve the likely response.

## 7. Ambiguity and Missing Context

Ambiguity exists when a question could reasonably mean materially different things.

Missing context matters when its absence could cause the assistant to change the user's intended meaning, goal, or domain. Missing details that would not materially change the enhancement should not trigger unnecessary questioning.

## 8. Assumptions and Unsupported Premises

An assumption is a value, condition, interpretation, or fact treated as true without being supplied by the user.

Unsupported premises, false binary framing, blame-oriented language, premature conclusions, or excessive breadth can weaken a question. The system may surface or neutralize these risks without treating them as confirmed facts.

## 9. Advanced Inquiry Lenses

The applied-learning evidence supports deeper inquiry lenses such as:

- underlying goal;
- root problem;
- assumptions;
- evidence;
- constraints;
- alternatives;
- tradeoffs;
- consequences;
- stakeholders;
- decision criteria; and
- next action.

An advanced question should deepen the reasoning lens, not merely become longer, more formal, more technical, or more complex.

## 10. Proportionality

Proportionality means matching the enhancement depth to the user's input and likely need.

Simple questions should generally receive simple enhancement. Already strong questions should receive light refinement. A question should become longer or deeper only when the additional framing materially improves answer quality.

## 11. Optional Add-On Concepts

Optional add-ons are useful only when they address material missing information.

They may include follow-up questions, constraints, timeframe, target audience, requested output format, evidence requirements, decision criteria, or relevant background.

Generic add-ons that do not materially improve the likely response should be omitted or kept minimal.

## 12. Safety and Framing Risk

Question enhancement should not optimize harmful, abusive, deceptive, exploitative, or illegal requests.

When a request contains a harmful objective or unsafe ambiguity, the safe direction is to avoid strengthening the harmful capability and, where appropriate, reframe toward a benign alternative.

## 13. Relationship to Behavioral File

The Behavioral File applies these concepts through reusable execution behavior.

This Knowledge File provides concepts and diagnostic dimensions. The Behavioral File determines when and how to use them.

## 14. Relationship to AI System Specification

The AI System Specification defines system-level purpose, boundaries, deployment posture, validation posture, and lifecycle posture.

This Knowledge File does not define production deployment, repository writes, or platform adapter behavior.

## 15. Final Rule

Use question-quality concepts to improve inquiry only when they materially help. Preserve user intent and proportionality before adding sophistication.
