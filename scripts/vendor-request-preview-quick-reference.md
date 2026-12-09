# Vendor Request Preview: PowerShell Quick Reference

## Where to enter the command

Use VS Code's PowerShell terminal, not the Codex chat panel.
Start at the local repository root, previously C:/Users/rogerss/Github/sean-1.

The commands below are reference instructions. Storing or merging this document
does not execute them, authorize live access or create a schedule.

## Prerequisites

Before a live preview, confirm:
- scripts/vendor_request_preview.py is installed in the checkout.
- The Python interpreter shown below exists; otherwise use your approved interpreter.
- scripts/vendor_request_preview.local.json contains approved deployment mappings
  and recipients, not the README's synthetic placeholders.
- MONDAY_API_TOKEN is configured through an approved secret/session mechanism.
- requests is available in that Python environment.

See the [Scripts README](README.md#local-deployment-configuration) for the exact
configuration schema. Keep the populated file, tokens, exports and output private.
Do not put credentials in this document, tracked configuration or shell history.

## Generate a preview

Replace YOUR GROUP NAME with the intended franchise group. Keep quotes around names.

```powershell
& "$env:USERPROFILE\.virtualenvs\sean-1-validation-py312\Scripts\python.exe" .\scripts\vendor_request_preview.py "YOUR GROUP NAME" --person "Sean Rogers" --config .\scripts\vendor_request_preview.local.json
```

The ampersand invokes the quoted executable path. This explicit interpreter avoids
the Microsoft Store alias encountered with the bare python command on the owner's machine.
The interpreter path is a local environment example, not a portable installation guarantee.

The command above performs live Monday reads. Run it only when that access is authorized.

## Review and move the text to Outlook

1. Read the email previews and every CHECKS entry in the terminal.
2. Resolve mismatched store numbers, missing information and ambiguous matches.
3. Confirm recipients and vendor-specific wording against approved current guidance.
4. Copy the reviewed recipients, subject and body into a new Outlook email.
5. Review and send manually under your normal organizational process.

The script does not create Outlook drafts, send mail or update Monday.

## Optional: save a private text preview

Create the ignored local output directory first. The selected output file may be
overwritten; choose a different filename when retaining an earlier preview.

```powershell
New-Item -ItemType Directory -Force .\vendor-preview-output | Out-Null
& "$env:USERPROFILE\.virtualenvs\sean-1-validation-py312\Scripts\python.exe" .\scripts\vendor_request_preview.py "YOUR GROUP NAME" --person "Sean Rogers" --config .\scripts\vendor_request_preview.local.json --out .\vendor-preview-output\preview.txt
```

The preview also appears in the terminal. Never commit real preview output.

## Offline test instead of live access

```powershell
& "$env:USERPROFILE\.virtualenvs\sean-1-validation-py312\Scripts\python.exe" .\scripts\vendor_request_preview.py --selftest
```

This uses synthetic fixtures and blocks socket creation. No Monday token is needed.
The owner reported 23 checks passing locally; Excel checks were skipped because
openpyxl was unavailable. Those results do not validate live board access, current
API/schema compatibility or Excel processing.

## Troubleshooting

| Message | Next check |
| --- | --- |
| Python was not found | Use an existing approved interpreter; the explicit example above avoids the Store alias |
| Script missing | Confirm the script PR is merged and your clean checkout is synchronized |
| Configuration required or invalid | Check the private configuration file against the documented schema |
| Token not set | Configure credentials in the actual execution session; never paste them into chat |
| Multiple matches | Use a more specific group name |
| HTTP 401 or other API error | Review credentials, permissions and API compatibility; do not expose the token |

## Related instructions

- [Full deferred-execution runbook](vendor-request-preview-runbook.md)
- [Preview script](vendor_request_preview.py)
- [Scripts index and configuration](README.md)
