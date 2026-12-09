# Vendor Request Preview: Deferred Execution Runbook

Status: Instructions only. No execution schedule or permission to run against live data is established by storing this document.

## Purpose and current boundary

Describe how an authorized operator can later run the vendor request preview script.
This documentation does not install the script, configure Monday, access boards,
send mail or create mail drafts. Reading or merging this runbook is not permission
for an agent to execute its commands.

The attached operational script is not included in this documentation-only change.
Before execution, obtain the approved script and place it at
scripts/vendor_request_preview.py in the authorized local checkout.

Do not assume a sanitized review copy has the same configuration requirements as
the operational attachment. Confirm the exact version before running it.
A copy that requires --config must have its approved local configuration supplied.

## Future execution prerequisites

Confirm all of the following before running:
- Explicit authorization for the chosen execution, data and environment.
- Approved script version installed at scripts/vendor_request_preview.py.
- Local checkout and working-tree state inspected; unrelated work preserved.
- Working Python interpreter; requests for live API mode.
- openpyxl if using the script's optional Excel-export mode.
- Approved Monday board/column mappings and recipient configuration.
- Token supplied by an approved secret/session mechanism; never committed.
- A private destination for any output containing customer or account data.

Do not install dependencies, replace an operational script or change credentials
merely because these instructions were uploaded.

## Operator walkthrough: run only when authorized later

The local repository used previously was C:/Users/rogerss/Github/sean-1.
Confirm that it is still the correct checkout.

1. Open the repository folder in VS Code.
2. Open a PowerShell terminal at the repository root.
3. Confirm the installed script version and inspect its usage.
4. Run the offline self-test before live access:

```powershell
python scripts/vendor_request_preview.py --selftest
```

Check both failures and SKIP messages. "All self-tests passed" does not mean that
skipped Excel tests, live API compatibility or real deployment mappings passed.

5. For live mode, supply MONDAY_API_TOKEN through the approved secret process in
   that session. Do not paste a token into a tracked file or command history.
   Confirm that the script's API-version and schema settings are still supported.
6. Preview the intended group, using approved local values:

```powershell
python scripts/vendor_request_preview.py "Example Group" --person "Reviewer"
```

If the installed version requires explicit local configuration, use its documented
--config option instead of assuming the command above is sufficient.

7. Review all previews and checks. Verify recipients, project matching, confirmed
   stores, expected counts, account formats, branch IDs, duplicate-request warnings
   and number mismatches. Vendor-specific invoice/NDA wording requires current
   organizational confirmation; this runbook does not establish vendor policy.
8. Save output only if authorized, to a private location outside tracked files:

```powershell
python scripts/vendor_request_preview.py "Example Group" --person "Reviewer" --out C:/private/vendor-preview.txt
```

The --out option writes a local file and may overwrite the selected destination.
Review the target before running. Do not commit real previews or exported boards.

No email-sending step is authorized or included.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Cannot open script | Confirm repository root and installed script path |
| Python unavailable | Select the approved installed interpreter |
| Missing dependency | Use the approved environment process; do not install automatically |
| Token not set | Configure the approved token in the same execution context |
| HTTP 401 | Check token validity and access without exposing the token |
| Multiple matched groups | Use a more specific group name; never choose silently |
| No linked store record | Review the relation mapping and approved source data |
| Configuration required | Confirm installed version and supply its approved local settings |
| Excel tests skipped | Report the gap; do not claim Excel support was validated |
| Unexpected output or API error | Stop and review; do not send or alter business records |

Opening a new terminal does not necessarily clear credentials inherited from the
operating system. Inspect the actual execution environment rather than assuming
session isolation.

## Deferring or scheduling execution

Uploading this runbook does not schedule it.

Before creating any future run, specify:
- Date, time and time zone, or a clearly defined trigger.
- One-time versus recurring execution.
- Authorized machine/runtime and script version.
- Group and person filters.
- Approved credential provisioning and permissions.
- Output destination, retention and intended audience.
- Failure handling and required human review.

A reminder can prompt an operator to run the process. It is different from a
scheduled executable job. A job requires an environment that actually has the
script, dependencies, private configuration and authorized credentials.

Until those details are established and execution is explicitly authorized,
keep the state "Documentation stored; execution deferred."

## Prior preparation record

Before the owner clarified the documentation-only scope, offline checks were run
on a sanitized local review copy: 23 checks passed and Excel-file checks were
skipped because openpyxl was unavailable. No Monday token or live data was used.
Those results do not establish that the operational attachment, future installed
copy, live API or Excel workflow has been validated.

## Related material

- [Scripts index](README.md)

No script code, token, board ID, recipient address, customer record or account
fixture is included in this documentation-only artifact.
