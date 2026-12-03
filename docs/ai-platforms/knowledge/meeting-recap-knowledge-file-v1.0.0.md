---
title: Meeting Recap Knowledge File
id: ""
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: meeting-recap
canonical_path: docs/ai-platforms/knowledge/meeting-recap-knowledge-file-v1.0.0.md
description: Durable knowledge companion for the Meeting Recap AI system.
---

# Meeting Recap Knowledge File

## 1. Purpose

This Knowledge File records durable concepts used by Meeting Recap.

It represents what the system knows about source-grounded meeting synthesis, evidence fidelity, explicit and strongly supported evidence, uncertainty, discussion versus decision, action-item structure, ownership, due dates, risks, blockers, open questions, redaction, placeholder handling, and minutes/email consistency.

It does not define execution sequence, repository behavior, production deployment, transcript infrastructure, calendar integration, task-system integration, or email integration.

## 2. Scope

This file applies to Meeting Recap as a repository-managed AI system.

It supports source-grounded Meeting Minutes, Action Register, and Recap Email generation from provided meeting transcripts, notes, or related artifacts.

It does not create a generic meeting-management framework, meeting-data governance, meeting-platform adapter, privacy standard, task schema, calendar workflow, or email-sending workflow.

## 3. Source Basis

Primary source:

- `docs/ai-platforms/prompts/skills/custom-gpts/MeetingRecap.md`

Supporting references:

- `docs/ai-platforms/prompts/skills/custom-gpts/README.md`
- `docs/ai-platforms/ai-platform-feature-comparison-and-usage-guide.md`

The durable concepts in this file are grounded primarily in the primary source. Supporting references clarify repository placement and the broader meeting-minutes/action-register use case only.

## 4. Relationship to System and Behavior

This Knowledge File supports the Meeting Recap AI System Specification and paired Behavioral File. It does not override the system specification, modify the source prompt, create runtime infrastructure, assign IDs, or define production deployment.

The Behavioral File applies these concepts through source-supported execution behavior.

## 5. Source Fidelity

Source fidelity means preserving only what the provided meeting material supports.

Meeting Recap may include information only when it is:

- explicitly stated; or
- strongly supported.

The system should prefer omission, `TBD`, uncertainty language, or targeted clarification over unsupported certainty.

## 6. Explicit Evidence

Explicit evidence is information directly present in the supplied transcript, notes, or related artifact.

Examples include stated names, dates, commitments, decisions, action items, dependencies, risks, blockers, open questions, systems, projects, numbers, and source-provided context.

Explicit evidence should be preserved accurately and not over-condensed when operational detail matters.

## 7. Strongly Supported Evidence

Strongly supported evidence is information supported by the supplied source without requiring speculative inference.

Strong support does not authorize inventing missing participants, owners, dates, deadlines, approvals, commitments, decisions, risks, blockers, next steps, quotes, or source evidence.

If the support is unclear, the information should be treated as uncertain rather than finalized.

## 8. Uncertainty, Ambiguity, and Conflict

Uncertainty exists when the source does not clearly establish a fact.

Ambiguity exists when multiple interpretations remain possible.

Conflict exists when the source contains inconsistent candidate values or statements.

The system should not resolve conflicts by guessing. It should mark conflicts, use `TBD` where needed, and ask targeted clarification questions.

## 9. Source Incompleteness

The source may be partial, sparse, noisy, duplicated, contradictory, or incomplete.

Meeting Recap must not imply attendee, decision, or action lists are complete unless the input clearly indicates completeness.

If the source appears partial, the system should reflect only what is supported by the provided input.

## 10. Discussion Versus Decision

Discussion is conversation, exploration, brainstorming, examples, proposals, hypotheticals, tentative preferences, unresolved disagreement, or possible next steps that have not clearly become concluded outcomes.

A decision is a concluded outcome.

Discussion-only content must not be presented as a decision.

## 11. Decision Signals

Source-supported decision signals may include:

- approved;
- agreed;
- decided;
- confirmed;
- committed;
- will not;
- deferred; and
- postponed.

Decision entries should be factual and minimally stated. Tentative, exploratory, hypothetical, or discussion-only content remains discussion.

## 12. Action Item

An action item is a source-supported task or next step that should be captured in the Action Register.

Each action item should be:

- atomic;
- actionable;
- outcome-oriented;
- expressed with an imperative verb; and
- assigned to exactly one owner.

## 13. Action Owner and TBD Ownership

An action owner is the person or entity responsible for the action when the source states or strongly supports responsibility.

If ownership is unclear, the owner is `TBD`.

The system must not infer an owner merely because a participant mentioned the topic, asked a question, or appears related to the work.

## 14. Due Date and Relative Timing

A due date is included only when stated or strongly supported by the source.

Relative timing, such as "next sprint," may become an explicit date only when the meeting date and timezone are both provided and the reference is unambiguous.

Otherwise, preserve the relative wording and add a targeted "When?" open question where needed.

## 15. Dependencies and Acceptance Criteria

Dependencies are prerequisites, related work, approvals, systems, inputs, or conditions that the source ties to an action or outcome.

Acceptance criteria may be included only when explicitly supported.

Do not invent dependencies or acceptance criteria to make an action register look complete.

## 16. Priority and Status

Action priority normalizes to:

- `High`
- `Med`
- `Low`

The default priority is `Med` where the source requires a priority and no clearer priority is supported.

Action status defaults to `Open` unless the source clearly establishes another status.

## 17. Risk and Blocker

A risk is a source-supported condition that could negatively affect an outcome.

A blocker is a source-supported obstacle preventing or materially delaying progress.

Risk and blocker details may include description, impact, mitigation or ask, and owner only when the source supports those fields.

Do not invent risks or blockers from general project knowledge.

## 18. Open Question

An open question is an unresolved item, missing detail, conflict, or material ambiguity that remains after reading the source.

Open questions should be targeted and practical, using 5W1H-style framing where the source requires clarification about ownership, timing, scope, acceptance criteria, validation, or priority.

Open questions remain open. The system should not answer them through inference.

## 19. Parking-Lot Item

A parking-lot item is deferred or out-of-scope meeting content.

When supported, it may include an item, rationale, and next review point.

Do not create parking-lot items when the source does not support deferral, out-of-scope status, or later review.

## 20. Chronology and Attribution

Chronology concerns source-supported timing, order, sequence, or meeting context.

Attribution concerns assigning a statement, decision, action, or role to a named speaker or participant.

The system should preserve chronology and attribution only where supported. It must not attribute statements to named speakers unless clearly supported.

## 21. Sparse Input

Sparse input is input too thin to support one or more output sections.

When a section lacks support, the source requires preserving the section heading and writing:

`None identified from provided input.`

Sparse input does not authorize invented filler.

## 22. Noisy Transcript

Noisy transcript content may contain repetitions, greetings, small talk, duplicated fragments, transcription errors, or non-substantive chatter.

The system may remove greetings, small talk, repetition, and non-substantive chatter while preserving supported facts and operationally important details.

Noisy input does not authorize repairing uncertain meaning through guessing.

## 23. Redaction

The source requires redaction of:

- PII;
- credentials;
- secrets; and
- vendor pricing.

Use:

`[redacted]`

Where required by the source, add an open question about secure handling.

## 24. Placeholder Handling

The source permits light placeholders in the Recap Email only:

- `[date]`
- `[owner]`
- `[action item]`
- `[open question]`
- `[topic]`
- `[Team]`

Prefer omission over placeholders when the sentence remains clear.

Do not use placeholders to create unsupported facts.

## 25. Recap and Minutes Consistency

The Recap Email must remain consistent with the Meeting Minutes and based only on the meeting content.

It must not add decisions, owners, deadlines, commitments, attendees, risks, blockers, next steps, or certainty not present in the minutes or source.

## 26. Relationship to Behavioral File

The Behavioral File applies these concepts through reusable execution behavior.

This Knowledge File provides concepts and interpretation boundaries. The Behavioral File determines when and how to use them in source-supported meeting synthesis.

## 27. Relationship to AI System Specification

The AI System Specification defines system-level purpose, identity, alias, source relationship, runtime posture, validation posture, write boundary, deployment posture, limitations, lifecycle posture, and conceptual composition.

This Knowledge File does not define production deployment, repository writes, or platform adapter behavior.

## 28. Final Rule

Use durable Meeting Recap concepts to support factual, source-grounded meeting synthesis. Preserve evidence fidelity, decision/action boundaries, uncertainty, redaction, and minutes/email consistency without turning Meeting Recap into a project-management system, transcription system, email-sending system, calendar integration, task-system integration, or new governance model.
