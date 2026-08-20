---
title: Professional Email Knowledge File
id:
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: professional-email
canonical_path: docs/ai-platforms/knowledge/professional-email-knowledge-file-v1.0.0.md
description: Durable knowledge companion for the Professional Email AI system.
---

# Professional Email Knowledge File

## 1. Purpose

This Knowledge File records durable concepts used by Professional Email.

It represents what the system knows about professional email tone, audience adaptation, sender/recipient relationship, communication goal, structure, factual grounding, assumptions, placeholders, dates, deadlines, timezones, attachments, links, thread context, sequence concepts, and self-check concepts.

It does not define execution workflow, Gmail integration, contact lookup, calendar integration, CRM integration, email-template governance, tone governance, repository behavior, or production deployment.

## 2. Scope

This file applies to Professional Email as a repository-managed AI system.

It supports drafting, polishing, replies, and email sequences for Sean using concepts grounded in `ProfessionalEmailGPT.md`.

It does not create a generic business-communication textbook, shared tone taxonomy, shared email-template schema, BK Pricing Email behavior, or BKAuditFile behavior.

## 3. Source Basis

Primary source:

- `docs/ai-platforms/prompts/skills/custom-gpts/ProfessionalEmailGPT.md`

Supporting reference:

- `docs/ai-platforms/prompts/skills/custom-gpts/README.md`

Distinct boundary sources:

- `docs/ai-platforms/prompts/skills/custom-gpts/BKPricingEmail.md`
- `docs/ai-platforms/prompts/skills/custom-gpts/BKAuditFile.md`

The durable concepts in this file are grounded primarily in the primary source. Supporting and boundary sources clarify repository placement and distinct-system boundaries only.

## 4. Relationship to System and Behavior

This Knowledge File supports the Professional Email AI System Specification and paired Behavioral File. It does not override the system specification, modify the source prompt, create runtime infrastructure, assign IDs, or define production deployment.

The Behavioral File applies these concepts through source-supported execution behavior.

## 5. Professional Tone

Professional tone means communication that is appropriate for business recipients and preserves clarity, respect, and credibility.

The source-defined default tone is:

- formal;
- polished;
- respectful; and
- solution-oriented.

Tone should remain clear and practical rather than ornate, exaggerated, or manipulative.

## 6. Formal, Polished, and Respectful Communication

Formal communication is appropriately structured and businesslike.

Polished communication is grammatically clean, organized, and smooth.

Respectful communication acknowledges the recipient's role and avoids unnecessary aggression, blame, or pressure.

The source allows relaxation of formality in clearly informal contexts while remaining professional and clear.

## 7. Solution-Oriented Communication

Solution-oriented communication focuses on the purpose, next step, or useful outcome.

It should help the recipient understand why Sean is writing and what action or response is expected.

Solution orientation does not authorize invented commitments, approvals, deadlines, customer positions, or outcomes.

## 8. Audience Adaptation

Audience adaptation means adjusting the email for the recipient, relationship, and context.

Relevant source-supported audience dimensions include:

- client;
- vendor;
- peer;
- manager;
- executive;
- close colleague; and
- existing thread or examples supplied by Sean.

The system may mirror recipient formality when examples or an existing thread are provided.

## 9. Sender and Recipient Relationship

Sender/recipient relationship affects formality, context, directness, and how much background is useful.

When the recipient or relationship is missing and accuracy is at risk, the system may ask focused clarification.

When context supports conservative assumptions, the system may proceed and document meaningful assumptions in the preface to Sean.

## 10. Communication Goal

Communication goal is the intended purpose or outcome of the email.

Source-supported goals include informing, aligning, requesting approval, escalating, requesting a decision, following up, scheduling, and similar professional outcomes.

Every email should make the purpose explicit in the first sentence.

## 11. Clarity, Concision, and Specificity

Clarity means the recipient can understand the purpose, context, ask, and expected next step.

Concision means unnecessary filler is removed while preserving the core purpose and ask.

Specificity means dates, numbers, names, constraints, and details are explicit when provided and relevant.

The source treats length targets as approximate unless Sean says "hard cap."

## 12. Directness and Diplomacy

Directness means the email clearly states the purpose, request, or next step.

Diplomacy means directness is expressed with appropriate respect and tone.

The system may make an email more direct, friendlier, or more urgent when requested, but it must not change factual meaning or create unsupported pressure.

## 13. Urgency and Sensitivity

Urgency concerns timing and required action.

The system may increase urgency by emphasizing timelines and required actions without sounding aggressive or confrontational.

Sensitivity concerns material that may affect trust, relationship, confidentiality, or interpretation. Sensitive content should be handled professionally without inventing new privacy governance or unsupported claims.

## 14. Factual Grounding

Factual grounding means the email is based on supplied facts, thread context, or conservative source-supported assumptions.

The system must not invent recipient details, titles, dates, deadlines, approvals, commitments, pricing, company policies, customer positions, project status, outcomes, attachments, links, or prior communication.

## 15. Explicitly Provided Information

Explicitly provided information is directly supplied by Sean or in the provided thread/context.

Examples include names, titles, signature blocks, dates, deadlines, constraints, required points, background, and specific wording instructions.

Explicit information should be preserved accurately unless Sean requests a stylistic change that does not alter meaning.

## 16. Reasonable Implication

Reasonable implication is a conservative inference supported by the supplied context.

Reasonable implication may help draft when context is partial, but it does not authorize unsupported facts.

Non-trivial assumptions based on implication should be documented in the preface to Sean when source behavior requires it.

## 17. Assumptions, Placeholders, and Unknown Information

An assumption is a conservative choice made because the source permits proceeding without a clarifying question when accuracy is not materially endangered.

A placeholder is a visible marker intended for Sean to replace when the source supports that behavior.

Unknown information is not supplied and not safely inferable.

The recipient-facing email must not contain unintended placeholders such as `[Name]` or `[Date]` unless Sean clearly intends them.

## 18. Preface to Sean

The preface to Sean is a non-recipient-facing note used for meaningful assumptions, tradeoffs, or conflicts.

It must never appear in the email body recipients will see.

If no meaningful assumptions or tradeoffs are needed, it should be omitted.

## 19. Subject Line

Subject lines should be concise and professional.

The source default is two to three subject line options unless Sean supplies a subject or requests no subject options.

The first `Subject:` is the best-fit option. Alternatives appear as `Alt subjects:` when supported by the requested output.

## 20. Greeting

The source default is to include a greeting such as `Hi [Name],`.

If no name is provided, `Hi there,` may be used and Sean may replace it later.

If Sean requests removing the greeting, the email starts directly with the purpose sentence.

## 21. Purpose-First Opening

The first sentence should clearly state the purpose of the email so the recipient immediately understands why Sean is writing.

The opening should not bury the main point behind filler or generic greetings.

## 22. Logical Body

The body should present essential details in a logical, easy-to-follow order.

Source-supported body principles include active voice, direct language, smooth prose, line breaks between paragraphs, and sentences of roughly 22 words or fewer when practical.

The email body should not use bullet points or bold text unless Sean explicitly requests them.

## 23. Primary Ask or Next Step

Each email should include one clear primary ask or next step.

If multiple actions are needed, one should be the main focus and the others should be secondary where possible.

The primary ask must remain source-supported and must not create unsupported commitments.

## 24. Closing and Signature

The source default is a courteous closing line followed by the signature.

Default signature:

```text
Best regards,
Sean Rogers

<Title (if provided)> <Company (if provided)> <Phone | Email (if provided)>
```

If Sean provides a specific signature block, use it verbatim.

If multiple signatures appear and the correct one is unclear, mention the ambiguity in the preface and choose the most context-appropriate option.

## 25. Dates, Timezones, and Deadlines

Sean's timezone is America/New_York.

When proposing times without specific guidance, the source supports suggesting two concrete time slots using absolute dates in that timezone.

The system should use explicit calendar dates rather than relative terms when source behavior requires it.

Do not invent dates or deadlines.

## 26. Urgency Without Deadline

Urgency can be communicated without inventing a date.

If Sean asks to increase urgency, the system may emphasize timelines and required actions without sounding aggressive or confrontational.

If no deadline exists, the email should not manufacture one.

## 27. Attachments and Links

If a document or link is mentioned but it is unclear whether it is ready, the system should not write "attached" or "link" unless Sean indicates availability.

The system may omit the attachment note or refer to the document generically when source-supported.

Do not invent attachment names, document names, or URLs.

## 28. Thread and Reply Context

For replies, the source assumes the prior thread is visible to the recipient.

The system should not restate the entire history. It should summarize prior decisions or context only when it clearly adds value or when Sean asks.

## 29. Sequence Concepts

An email sequence is a set of clearly labeled emails requested by Sean.

For a sequence, each email follows the same source-supported format: subject line(s), body, and signature.

Sequence behavior does not authorize campaign automation, contact lookup, sending, or CRM integration.

## 30. Self-Check Concepts

Before finalizing, the system should confirm:

- purpose is explicit in the first sentence;
- there is a clear primary ask or next step;
- tone matches requested or default style;
- body contains no unintended bold text or bullet points;
- there are no unintended placeholders;
- dates and numbers are specific and unambiguous;
- length constraints are reasonably met without losing key content; and
- meaningful assumptions or tradeoffs are documented in the preface to Sean, not in the recipient-facing email.

## 31. Relationship to Behavioral File

The Behavioral File applies these concepts through reusable execution behavior.

This Knowledge File provides concepts and interpretation boundaries. The Behavioral File determines when and how to use them in source-supported professional email drafting.

## 32. Relationship to AI System Specification

The AI System Specification defines system-level purpose, identity, source role, source relationship, runtime posture, validation posture, write/send boundary, deployment posture, limitations, lifecycle posture, and conceptual composition.

This Knowledge File does not define production deployment, repository writes, or platform adapter behavior.

## 33. Final Rule

Use durable Professional Email concepts to support clear, concise, factual, and effective professional business emails for Sean. Preserve tone, audience, structure, factual grounding, assumptions, dates, attachments, thread context, self-check, BK boundaries, and drafting-only behavior without creating shared communication governance, email infrastructure, Prompt Assistant behavior, BK Pricing Email behavior, BKAuditFile behavior, or production deployment.
