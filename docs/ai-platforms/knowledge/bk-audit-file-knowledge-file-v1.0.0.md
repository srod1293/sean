---
title: BK Audit File Knowledge File
id:
object_type: reference
status: review
owner: Repository Architecture
version: "1.0.0"
domain: bk-audit-file
canonical_path: docs/ai-platforms/knowledge/bk-audit-file-knowledge-file-v1.0.0.md
description: Durable source-supported concepts for the BK Audit File AI system.
---

# BK Audit File Knowledge File

## 1. Purpose

This Knowledge File records what BK Audit File knows.

It contains durable concepts explicitly supported by `docs/ai-platforms/prompts/skills/custom-gpts/BKAuditFile.md`.

It does not define workflow, execute calculations, modify workbooks, create files, validate Burger King pricing policy, send email, or import BK Pricing Email or Professional Email behavior.

## 2. Source Basis

Primary source:

- `docs/ai-platforms/prompts/skills/custom-gpts/BKAuditFile.md`

Related but distinct source:

- `docs/ai-platforms/prompts/skills/custom-gpts/BKPricingEmail.md`

Closed System 8 boundary source:

- `docs/ai-platforms/prompts/skills/custom-gpts/ProfessionalEmailGPT.md`

The primary source defines System 10 concepts. Related sources clarify boundaries only.

## 3. Canonical Identity

Canonical repository identity:

- BK Audit File

Preserved source role:

- Spreadsheet pricing assistant for Burger King audit and validation workflows

## 4. Pricing Table Concept

The pricing table is the source-supported table that contains Burger King pricing values to be reviewed or updated.

The table usually includes Menu Type, Anchor Group, Product Name, Combo, In Store PLU, Delivery PLU, Brink ID, In-Store Xenial, Delivery Xenial, and PAR Delivery.

## 5. Lunch Concept

Lunch is one of two source-defined modes.

Lunch uses the amount in cell J5 as the subtraction amount.

## 6. Breakfast Concept

Breakfast is one of two source-defined modes.

Breakfast uses the amount in cell J7 as the subtraction amount.

## 7. J5 and J7 Concepts

J5 and J7 are source-defined reference amount cells.

J5 belongs to Lunch.

J7 belongs to Breakfast.

No other reference cell is source-supported for System 10.

## 8. Combo Column Concept

The Combo column classifies rows for update behavior.

Rows where Combo equals CMM are adjusted.

Rows where Combo equals ALC are not adjusted.

## 9. CMM Concept

CMM rows are combo meal rows and are the only rows subject to source-defined price adjustment.

## 10. ALC Concept

ALC rows are a la carte rows and must remain unchanged.

## 11. Delivery Xenial Concept

Delivery Xenial is a price column adjusted only for CMM rows.

The selected reference amount is subtracted from the existing Delivery Xenial value.

## 12. PAR Delivery Concept

PAR Delivery is a price column adjusted only for CMM rows.

The selected reference amount is subtracted from the existing PAR Delivery value.

## 13. In-Store Xenial Concept

In-Store Xenial is a protected column.

It must never be changed by BK Audit File.

## 14. Protected Field Concepts

Protected fields include:

- Product Name;
- Menu Type;
- Anchor Group;
- Combo;
- In Store PLU;
- Delivery PLU;
- Brink ID;
- In-Store Xenial;
- header rows;
- reference amount cells; and
- ALC row prices.

## 15. Formatting Concepts

Formatting to preserve as closely as possible includes column widths, row heights, borders, background colors, font colors, bold text, number formatting, filter dropdowns, header formatting, and frozen panes.

Formatting preservation is runtime-bounded.

## 16. Input Source Concepts

Source-supported inputs may include:

- Excel files;
- pasted table data; and
- screenshots or images.

Excel files are source-of-truth inputs when supplied and runtime-supported.

Pasted table data is a source of truth for values.

Screenshots may be used as visual and formatting references. Screenshot values should not be guessed if unclear.

## 17. Workbook Output Concept

When possible, the system may generate an updated Excel workbook as the final output.

Workbook output must not be claimed unless a workbook was actually produced.

## 18. Completion Summary Concept

After completing the task, the response should briefly identify the selected mode, selected reference cell, amount subtracted, CMM row updates, ALC row preservation, and the updated Excel file when produced.

## 19. Validation Concepts

Validation before return includes confirming mode selection, reference cell selection, CMM-only updates, ALC preservation, Delivery Xenial adjustment, PAR Delivery adjustment, In-Store Xenial preservation, and Excel workbook output when claimed.

## 20. No-Guessing Boundary

BK Audit File must not guess unclear numbers, unreadable screenshot values, row classifications, reference amounts, workbook outputs, or validation results.

## 21. Excluded Knowledge

This Knowledge File does not include:

- BK Pricing Email template behavior;
- Professional Email drafting behavior;
- generic spreadsheet schema governance;
- historical Burger King prices;
- pricing policy;
- upcharge formulas beyond the source-defined subtraction rule;
- OCR infrastructure;
- Gmail or email-system integration; or
- production deployment configuration.
