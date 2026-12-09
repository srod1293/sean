# Scripts

This folder contains helper scripts, automation files, and repeatable utilities used to support the repository.

## Purpose

Use this folder for scripts that help automate repetitive work, process files, validate data, generate outputs, or support project maintenance.

Scripts should make work easier to repeat, easier to review, and less dependent on manual steps.

## Recommended Contents

Examples of scripts that may belong here:

- Data cleanup scripts
- File processing scripts
- Report generation scripts
- Validation scripts
- Setup scripts
- Deployment helpers
- Maintenance utilities
- Automation workflows

## Suggested File Naming

Use clear names that describe what the script does.

Examples:

```text
validate-pricing-data.py
generate-report.py
clean-export-file.py
setup-environment.sh
archive-old-files.py
```

## Runbooks

- [Vendor Request Preview: PowerShell Quick Reference](vendor-request-preview-quick-reference.md) — Command, prerequisites, terminal output and manual Outlook handoff.

- [Vendor Request Preview: Deferred Execution Runbook](vendor-request-preview-runbook.md) — Instructions only; execution and scheduling remain deferred.

## Vendor request preview script

[Vendor request preview](vendor_request_preview.py) is a sanitized preview-only utility.
The script does not send mail, create drafts, or update Monday. Live execution remains
deferred. --out writes a local file and may overwrite its destination.

### Offline self-test

```powershell
python scripts/vendor_request_preview.py --selftest
```

This uses synthetic data and blocks socket creation. It requires no token or requests
package. Excel-file tests require openpyxl; otherwise they explicitly report SKIP.
Passing the other checks does not establish Excel or live API compatibility.

### Local deployment configuration

The repository copy has no live board/column mappings, named contacts, customer
fixtures or real account values. Before any separately authorized operational run,
create scripts/vendor_request_preview.local.json locally with approved values:

```json
{
  "tracker_board_id": 1,
  "tracker_cols": {
    "project": "project_column_id",
    "sites": "sites_column_id",
    "fic": "assignee_column_id",
    "phase": "phase_column_id",
    "sent": "sent_column_id",
    "emails": "emails_column_id",
    "relation": "relation_column_id"
  },
  "store_parent_project_col": "parent_project_column_id",
  "subitem_cols": {
    "location": "location_column_id",
    "vendor": "vendor_column_id",
    "branch": "branch_column_id",
    "account": "account_column_id",
    "confirmed": "confirmed_column_id"
  },
  "pfg_to": ["pfg@example.invalid"],
  "panos_to": ["panos@example.invalid"],
  "sysco_to": ["sysco@example.invalid"],
  "usfoods_cc": ["implementation@example.invalid"],
  "excluded_email_domain": "@corporate.example.invalid",
  "footer": ["Implementation Reviewer", "Implementation team"]
}
```

These are synthetic placeholders, not real board settings. Supply the file with
--config scripts/vendor_request_preview.local.json or MONDAY_PREVIEW_CONFIG.
The schema is strict; a missing configuration is rejected before live queries.

The API endpoint is fixed to api.monday.com. The inherited API version is 2024-10;
current availability and board/schema compatibility have not been tested.
Live mode requires requests and MONDAY_API_TOKEN supplied through an approved secret
mechanism. Do not put tokens into shell history or tracked files. A private .env
beside the script is supported and remains ignored.

Excel mode requires openpyxl and both --tracker-xlsx and --stores-xlsx. It expects
the workflow's original export headings such as PAR Project Name, FIC Assigned,
Mainline Vendor and Confirm Address. Actual export compatibility is unverified.

Keep populated settings, exports and output private. vendor_request_preview.local.json
and vendor-preview-output/ are ignored as a convenience; inspect staged files before
committing anything. Do not force-add them.

Vendor-specific invoice and NDA text is inherited source behavior, not independently
verified current policy. Review it before any manual use. Transfer credentials only
through approved secure channels.

For later operational execution, follow the [deferred runbook](vendor-request-preview-runbook.md).
The runbook's documentation-only upload statement describes its original change;
this separate change supplies the sanitized script. No schedule or live execution
is authorized by either file being present.
