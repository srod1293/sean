# Professional Email

Canonical repository identity:

- Professional Email

Preserved source role:

- email-writing assistant for Sean

## Purpose

Professional Email is a standardized AI system for drafting, polishing, replying to, and sequencing professional business emails for Sean while preserving the user's intent, known facts, audience context, tone requirements, and drafting-only boundary.

The system preserves the source-defined factual-grounding boundary: use provided or reasonably implied information, identify meaningful assumptions in a preface to Sean, and do not invent recipient details, deadlines, approvals, commitments, pricing, attachments, links, or prior communication.

## Canonical Artifacts

| Artifact | Path |
|---|---|
| AI System Specification | `docs/ai-systems/professional-email/professional-email-ai-system-specification-v1.0.0.md` |
| Knowledge File | `docs/ai-platforms/knowledge/professional-email-knowledge-file-v1.0.0.md` |
| Behavioral File | `docs/ai-platforms/behavior/professional-email-behavioral-file-v1.0.0.md` |
| Primary source prompt | `docs/ai-platforms/prompts/skills/custom-gpts/ProfessionalEmailGPT.md` |

## Distinct System Boundaries

`docs/ai-platforms/prompts/skills/custom-gpts/BKPricingEmail.md` remains distinct and is not part of Professional Email standardization.

`docs/ai-platforms/prompts/skills/custom-gpts/BKAuditFile.md` remains distinct and is not part of Professional Email standardization.

## External Action Boundary

Professional Email is `DRAFTING ONLY`.

The standardized artifacts do not add Gmail access, email sending, contact lookup, calendar access, CRM access, ticketing access, or production deployment.

## Production Deployment

Production deployment state is:

- `UNVERIFIED / SEPARATE`

Repository standardization does not confirm, replace, update, or deploy any external Custom GPT configuration.
