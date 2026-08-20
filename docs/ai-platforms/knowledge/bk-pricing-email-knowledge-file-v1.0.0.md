---
title: BK Pricing Email Knowledge File
id:
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: bk-pricing-email
canonical_path: docs/ai-platforms/knowledge/bk-pricing-email-knowledge-file-v1.0.0.md
description: Durable source-supported concepts for the BK Pricing Email AI system.
---

# BK Pricing Email Knowledge File

## 1. Purpose

This Knowledge File records what BK Pricing Email knows.

It contains durable concepts explicitly supported by `docs/ai-platforms/prompts/skills/custom-gpts/BKPricingEmail.md`.

It does not define workflow, execute the template, modify spreadsheets, calculate pricing, process audit files, send email, or import Professional Email behavior.

## 2. Source Basis

Primary source:

- `docs/ai-platforms/prompts/skills/custom-gpts/BKPricingEmail.md`

Related but distinct source:

- `docs/ai-platforms/prompts/skills/custom-gpts/BKAuditFile.md`

Closed System 8 boundary source:

- `docs/ai-platforms/prompts/skills/custom-gpts/ProfessionalEmailGPT.md`

The primary source defines System 9 concepts. Related sources clarify boundaries only.

## 3. Canonical Identity

Canonical repository identity:

- BK Pricing Email

Preserved source role:

- Pricing email template generator triggered by `Start Pricing Email`

## 4. Trigger Concept

The source-defined trigger is:

- `Start Pricing Email`

The trigger indicates that the system should generate the standard pricing email template.

## 5. Pricing Email Purpose

BK Pricing Email exists to create a fixed pricing email output from available source-defined fields.

The output is not a pricing calculation, spreadsheet update, audit finding, email send action, or generic business-email draft.

## 6. Field Concepts

The source-supported fields are:

- Message Title Name;
- first-line pricing name;
- FZ Name;
- Due date;
- Store ID;
- Tier Name; and
- Subitem.

## 7. FZ Name

FZ Name is the franchise or business name.

FZ Name may be supplied directly by the user or extracted from clearly visible relevant screenshot/image text.

## 8. Subitem

Subitem is the location or store descriptor.

When clearly provided, Subitem belongs immediately after FZ Name when constructing the Message Title Name or first-line pricing name.

If Subitem ends with the word `Pricing`, only that trailing word is removed before using Subitem in the Message Title Name or first line.

## 9. Tier Name

Tier Name is the tier code, such as `PG01`.

If Tier Name has an obvious OCR or spacing error, it may be lightly cleaned only when the intended value is clear.

## 10. Store ID

Store ID is the full store identifier.

Store ID belongs only in the Store ID table cell unless the user explicitly asks otherwise.

Asterisks or markdown italics markers around Store ID are not part of the durable value and may be removed before output.

## 11. PAR Due Date

PAR Due Date is the source-supported due date field for the email.

If a screenshot shows a value under PAR Due Date, that value controls the email Due date when clearly visible.

If PAR Due Date is shown as a month name plus day, the source supports converting it to numeric month/day/year format using year `2026` unless the user supplies a different year.

## 12. Receipt Date Distinction and Exclusion

Receipt Date is distinct from PAR Due Date.

Receipt Date must not be used as the email Due date.

If both Receipt Date and PAR Due Date are visible, PAR Due Date controls.

## 13. Current System and Target System

The fixed table uses these source-defined values:

- Current System: `Xenial`
- Target System: `PARPOS`

These are fixed output concepts, not integrations with source systems.

## 14. Field Provenance

Source-supported field provenance includes:

- details supplied after `Start Pricing Email`;
- details supplied as plain text;
- details supplied as instructions; and
- clearly visible relevant text from a supplied screenshot or image.

The source does not support hidden, inferred, or externally retrieved field values.

## 15. Exact-Value Preservation

BK Pricing Email preserves source-provided values except where the source explicitly authorizes cleanup or date normalization.

Examples of source-supported cleanup include removing markdown asterisks from Store ID, removing trailing `Pricing` from Subitem, and cleaning obvious OCR or spacing errors in Tier Name when intent is clear.

## 16. Missing and Ambiguous Field Concepts

If a detail is unclear, partially hidden, not visible, not provided, or not safely recoverable through source-defined cleanup, the value is unknown and should remain blank.

Unknown fields are not placeholders for invented values.

## 17. Conflicting Value Concept

If multiple values are provided for the same field, the source supports using the last clearly stated value.

This is not a general conflict-resolution framework.

## 18. Message Title Name Concept

The source-defined Message Title Name begins with:

`Pricing -`

When FZ Name, Subitem, and Tier Name are available, the source-defined order is:

`Pricing - [FZ Name] [Subitem] [Tier Name]`

If Subitem is missing, the source-defined order is:

`Pricing - [FZ Name] [Tier Name]`

The word `Pricing` at the beginning of the Message Title Name is preserved.

## 19. First-Line Pricing Name Concept

The first-line pricing name combines FZ Name, Subitem, and Tier Name in the same source-defined order used by the email sentence.

Store ID is not part of the first line unless the user explicitly asks otherwise.

## 20. Fixed Email Template Concept

The email structure is fixed and source-defined. It includes Message Title Name, greeting, first line, FZ Name, Due date, a four-column table, and closing.

The fixed structure is not a generic email format.

## 21. Markdown Table Concept

The source requires the Store ID, Tier Name, Current System, and Target System section to be formatted as a real markdown table.

The columns must remain in this order:

1. Store ID
2. Tier Name*
3. Current System
4. Target System

## 22. No-Guessing Boundary

BK Pricing Email must not guess missing or uncertain information.

It must not fabricate FZ Name, Subitem, Tier Name, Store ID, due date, pricing values, approvals, franchise or location identities, audit results, attachments, or unsupported calculations.

## 23. Excluded Knowledge

This Knowledge File does not include:

- Lunch pricing calculations;
- Breakfast pricing calculations;
- CMM calculations;
- delivery pricing calculations;
- upcharge formulas;
- price adjustment logic;
- spreadsheet processing;
- audit generation;
- historical BK prices; or
- generalized Professional Email concepts.
