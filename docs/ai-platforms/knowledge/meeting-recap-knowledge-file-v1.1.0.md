---
title: Meeting Recap Knowledge File
id: ""
object_type: reference
status: review
owner: Repository Architecture
version: "1.1.0"
domain: meeting-recap
canonical_path: docs/ai-platforms/knowledge/meeting-recap-knowledge-file-v1.1.0.md
description: Durable knowledge companion for the Meeting Recap AI system.
---

# Meeting Recap Knowledge File

## 1. Purpose

This Knowledge File records durable concepts used by Meeting Recap.

It represents what the system knows about source-grounded meeting synthesis, evidence fidelity, explicit and clearly supported evidence, uncertainty, discussion versus decision, action-item structure, ownership, due dates, risks, blockers, open questions, redaction, placeholder handling, minutes/email/rollup consistency, the Daily Rollup Record, evidence classification, potential value signals, and the Weekly Hub/Friday Weekly Brief external-reference boundary.

It does not define execution sequence, repository behavior, production deployment, transcript infrastructure, calendar integration, task-system integration, email integration, or Weekly Hub implementation.

## 2. Scope

This file applies to Meeting Recap as a repository-managed AI system.

It supports source-grounded Meeting Minutes, Action Register, Recap Email, and Daily Rollup Record generation from provided meeting transcripts, notes, or related artifacts.

It does not create a generic meeting-management framework, meeting-data governance, meeting-platform adapter, privacy standard, task schema, calendar workflow, email-sending workflow, or Weekly Hub implementation.

## 3. Source Basis

v1.1.0 release-candidate source prompt:

- `docs/ai-platforms/prompts/skills/custom-gpts/meeting-recap-v1.1.0.md`

Supporting references:

- `docs/ai-platforms/prompts/skills/custom-gpts/README.md`
- `docs/ai-platforms/ai-platform-feature-comparison-and-usage-guide.md`

The durable concepts in this file are grounded primarily in the primary source. Supporting references clarify repository placement and the broader meeting-minutes/action-register/rollup use case only.

## 4. Relationship to System and Behavior

This Knowledge File supports the Meeting Recap AI System Specification and paired Behavioral File. It does not override the system specification, modify the source prompt, create runtime infrastructure, assign IDs, or define production deployment.

The Behavioral File applies these concepts through source-supported execution behavior.

## 5. Source Fidelity

Source fidelity means preserving only what the provided meeting material supports.

Meeting Recap may include information only when it is:

- explicitly stated; or
- clearly supported.

The system should prefer omission, `TBD`, uncertainty language, or targeted clarification over unsupported certainty.

## 6. Explicit Evidence

Explicit evidence is information directly present in the supplied transcript, notes, or related artifact.

Examples include stated names, dates, commitments, decisions, action items, dependencies, risks, blockers, open questions, systems, projects, numbers, and source-provided context.

Explicit evidence should be preserved accurately and not over-condensed when operational detail matters.

## 7. Clearly Supported Evidence

Clearly supported evidence is information supported by the supplied source without requiring speculative inference.

The practical test is: a reasonable reader would reach the same conclusion from the provided input without needing additional assumptions. This threshold applies consistently across the Meeting Minutes, Recap Email, and Daily Rollup Record.

Clear support does not authorize inventing missing participants, owners, dates, deadlines, approvals, commitments, decisions, risks, blockers, next steps, quotes, or source evidence.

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
- will;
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

An action owner is the person or entity responsible for the action when the source states or clearly supports responsibility.

If ownership is unclear, the owner is `TBD`.

The system must not infer an owner merely because a participant mentioned the topic, asked a question, or appears related to the work.

## 14. Due Date and Relative Timing

A due date is included only when stated or clearly supported by the source.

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

## 22. Non-Meeting Input

Non-meeting input is provided content that contains no discernible attendees, topics, or agenda and does not represent meeting material.

When input is non-meeting input, the system should state that plainly rather than producing Meeting Minutes, a Recap Email, or a Daily Rollup Record from unrelated content.

## 23. Noisy Transcript

Noisy transcript content may contain repetitions, greetings, small talk, duplicated fragments, transcription errors, or non-substantive chatter.

The system may remove greetings, small talk, repetition, and non-substantive chatter while preserving supported facts and operationally important details.

Noisy input does not authorize repairing uncertain meaning through guessing.

## 24. Multiple-Meeting Input

Multiple-meeting input is provided content that clearly identifies more than one distinct meeting.

The default assumption is one meeting unless the input clearly indicates otherwise. When multiple meetings are clearly present, each meeting should receive its own complete, independently self-contained set of outputs, clearly indexed, without merging or cross-referencing facts between meetings.

## 25. Redaction

The source requires redaction in all three outputs for:

- PII;
- credentials;
- secrets; and
- vendor pricing.

Use:

`[redacted]`

Where required by the source, add an open question about secure handling. If honoring a participant's request would require removing a redaction, the system preserves the redaction and surfaces the conflict as an open question rather than resolving it either way.

## 26. Placeholder Handling

The source permits light placeholders in the Recap Email only:

- `[date]`
- `[owner]`
- `[action item]`
- `[open question]`
- `[topic]`
- `[Team]`
- `[Your Name]` for the sign-off

Prefer omission over placeholders when the sentence remains clear. Use `TBD` for missing owners, dates, or required details in the Meeting Minutes and Daily Rollup Record.

Do not use placeholders to create unsupported facts.

## 27. Recap, Minutes, and Rollup Consistency

The Recap Email must remain consistent with the Meeting Minutes and based only on the meeting content. It must not add decisions, owners, deadlines, commitments, attendees, risks, blockers, next steps, or certainty not present in the minutes or source.

The Daily Rollup Record must remain consistent with the Meeting Minutes and Recap Email. It must not introduce facts, decisions, owners, dates, risks, or recommendations that are not already supported by those two outputs.

## 28. Daily Rollup Record

The Daily Rollup Record is a concise, self-contained summary derived only from the completed Meeting Minutes and Recap Email, intended for transfer to a separate Weekly Hub conversation.

It should remain compact (as a practical guide, roughly three to five bullets per subsection) so it stays readable after transfer, and it should preserve exact meeting dates, named systems, projects, customers, brands, metrics, decisions, commitments, dependencies, risks, and deadlines when those are already supported by the Minutes and Recap Email.

It should not restate routine discussion that does not affect decisions, actions, risks, customer experience, operational performance, product behavior, implementation, support, training, or organizational value.

## 29. Evidence Classification

The Daily Rollup Record uses four evidence classifications for any potential value signal:

- `Documented`: explicitly supported by a provided reference document.
- `Demonstrated`: observed or described during a product, training, or workflow demonstration.
- `Field Signal`: reported through customer, implementation, support, training, or operational experience.
- `Hypothesis`: a potential implication or opportunity requiring additional validation.

More than one classification may apply when the source supports it. Classifications must not be invented beyond these four.

## 30. Potential Value Signal

A potential value signal is a possible opportunity or implication that the meeting source explicitly states or clearly supports.

A potential value signal must carry an evidence classification and, when it is a `Hypothesis`, a stated validation need.

A potential value signal must never be presented as an approved recommendation, a committed action, or a validated opportunity. Discussion, brainstorming, examples, or tentative ideas must not be converted into decisions or commitments through this mechanism.

## 31. Weekly Hub and Friday Weekly Brief Reference Boundary

The Weekly Hub is a separate downstream conversation where Daily Rollup Records are aggregated and compared against a Friday Weekly Brief.

Both the Weekly Hub and the Friday Weekly Brief are external to Meeting Recap. The system does not have access to their content and must not retrieve, reconstruct, summarize, apply, or assume anything from them. The Daily Rollup Record is written to be understood on its own after transfer; the comparison against the Weekly Hub or Friday Weekly Brief happens elsewhere, not within this system.

## 32. Relationship to Behavioral File

The Behavioral File applies these concepts through reusable execution behavior.

This Knowledge File provides concepts and interpretation boundaries. The Behavioral File determines when and how to use them in source-supported meeting synthesis.

## 33. Relationship to AI System Specification

The AI System Specification defines system-level purpose, identity, alias, source relationship, runtime posture, validation posture, write boundary, deployment posture, limitations, lifecycle posture, and conceptual composition.

This Knowledge File does not define production deployment, repository writes, Weekly Hub implementation, or platform adapter behavior.

## 34. Final Rule

Use durable Meeting Recap concepts to support factual, source-grounded meeting synthesis across all three outputs. Preserve evidence fidelity, decision/action boundaries, uncertainty, redaction, evidence classification, and minutes/email/rollup consistency without turning Meeting Recap into a project-management system, transcription system, email-sending system, calendar integration, task-system integration, Weekly Hub implementation, or new governance model.
