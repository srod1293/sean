# BK Audit File

BK Audit File is the canonical repository identity for the spreadsheet pricing assistant for Burger King audit and validation workflows.

## Purpose

BK Audit File helps update Burger King pricing tables based on whether the user requests Lunch or Breakfast. It applies source-defined pricing adjustments to CMM combo rows while preserving ALC rows, protected columns, reference cells, and spreadsheet formatting as closely as possible.

## Canonical Artifacts

- AI System Specification: `docs/ai-systems/bk-audit-file/bk-audit-file-ai-system-specification-v1.0.0.md`
- Knowledge File: `docs/ai-platforms/knowledge/bk-audit-file-knowledge-file-v1.0.0.md`
- Behavioral File: `docs/ai-platforms/behavior/bk-audit-file-behavioral-file-v1.0.0.md`
- Primary source: `docs/ai-platforms/prompts/skills/custom-gpts/BKAuditFile.md`

## Historical standardization

- [Standardization completion report](phase-4-priority-3-system-10-bk-audit-file-standardization-completion-report.md)

## Boundaries

BK Audit File is distinct from BK Pricing Email. It does not generate the fixed pricing email template, use `Start Pricing Email`, apply PAR Due Date rules, or produce the BK Pricing Email output structure.

BK Audit File is distinct from Professional Email. It does not draft or polish business emails, provide subject options, adapt tone, create sequences, or access Gmail.

Workbook input and output are runtime-bounded capabilities. The canonical system behavior preserves the source-defined spreadsheet workflow without creating new spreadsheet infrastructure.

Production deployment is `UNVERIFIED / SEPARATE`.
