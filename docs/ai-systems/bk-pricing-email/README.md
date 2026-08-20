# BK Pricing Email

BK Pricing Email is the canonical repository identity for the pricing email template generator triggered by `Start Pricing Email`.

## Purpose

BK Pricing Email generates the source-defined Burger King pricing email template from user-supplied details, plain text instructions, or clearly visible relevant text in a supplied screenshot or image.

## Canonical Artifacts

- AI System Specification: `docs/ai-systems/bk-pricing-email/bk-pricing-email-ai-system-specification-v1.0.0.md`
- Knowledge File: `docs/ai-platforms/knowledge/bk-pricing-email-knowledge-file-v1.0.0.md`
- Behavioral File: `docs/ai-platforms/behavior/bk-pricing-email-behavioral-file-v1.0.0.md`
- Primary source: `docs/ai-platforms/prompts/skills/custom-gpts/BKPricingEmail.md`

## Boundaries

BK Pricing Email is distinct from Professional Email. It does not import generic drafting, polishing, subject-option, signature, sequence, reply, or adaptive-tone behavior from System 8.

BK Pricing Email is distinct from BKAuditFile. It does not perform spreadsheet processing, Lunch or Breakfast calculations, CMM row adjustments, price adjustment logic, or audit-file generation.

Pricing data grounding is limited to explicitly provided details, clearly visible relevant screenshot or image text, and source-defined transformations.

The calculation and validation boundary is `COMMUNICATION + SOURCE-DEFINED VALIDATION`. The system performs only source-defined field selection, cleanup, date normalization, and output-format validation. It performs no independent pricing calculation.

The email output model is `FIXED`.

The tone model is `FIXED`.

The email send boundary is `DRAFTING ONLY`.

Production deployment is `UNVERIFIED / SEPARATE`.
