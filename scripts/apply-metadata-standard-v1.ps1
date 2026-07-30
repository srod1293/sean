[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"

$metadataStandardPath = Join-Path `
    (Get-Location).Path `
    "docs\architecture\03-metadata-standard.md"

if (-not (Test-Path -LiteralPath $metadataStandardPath)) {
    throw "Metadata standard not found: $metadataStandardPath"
}

function Write-Utf8WithoutBom {
    param(
        [Parameter(Mandatory)]
        [string]$Path,

        [Parameter(Mandatory)]
        [string]$Content
    )

    $encoding = New-Object System.Text.UTF8Encoding($false)

    [System.IO.File]::WriteAllText(
        $Path,
        $Content,
        $encoding
    )
}

$content = [System.IO.File]::ReadAllText(
    $metadataStandardPath
)

$updatedContent = $content
$fence = ([char]96).ToString() * 3

# ------------------------------------------------------------
# Amendment 1: Correct the documentation typo.
# ------------------------------------------------------------

$updatedContent = $updatedContent.Replace(
    "architecture handbook documentswhile",
    "architecture handbook documents while"
)

# ------------------------------------------------------------
# Amendment 2: Add Architecture Handbook requirements.
# ------------------------------------------------------------

$architectureHeading = "### Architecture Handbook Requirements"

if (-not $updatedContent.Contains($architectureHeading)) {
    $anchor = "Supporting repository files are not required to use all four fields."

    if (-not $updatedContent.Contains($anchor)) {
        throw "Could not find the Architecture Handbook insertion point."
    }

    $architectureSection = @"

### Architecture Handbook Requirements

Architecture Handbook documents located under `docs/architecture/` require the
four universal metadata fields plus:

${fence}yaml
owner:
version:
canonical_path:
$fence

These additional fields support:

- clear maintenance responsibility
- meaningful version tracking
- canonical repository routing
- architecture governance
- reliable human and AI navigation

These fields remain recommended rather than universally required for other
managed Knowledge Objects unless an object-specific standard makes them
mandatory.
"@

    $updatedContent = $updatedContent.Replace(
        $anchor,
        $anchor + $architectureSection
    )
}

# ------------------------------------------------------------
# Amendment 3: Strengthen relationship requirements.
# ------------------------------------------------------------

$relationshipFinalSentence = `
    "Relationship targets must use stable Knowledge Object IDs."

if (-not $updatedContent.Contains($relationshipFinalSentence)) {
    $relationshipPattern = (
        '(?ms)' +
        'Relationship values should use stable IDs rather than file paths whenever possible\.' +
        '\s*' +
        'The relationship model is defined in:' +
        '\s*' +
        '```text\s*' +
        'docs/architecture/04-relationship-model\.md\s*' +
        '```\s*' +
        'Relationships should be omitted when they do not provide useful context\.'
    )

    $relationshipReplacement = @"
Relationship targets must use stable Knowledge Object IDs.

Do not use conceptual slugs, titles, filenames, or file paths as relationship
targets when the target is a managed Knowledge Object.

Concepts that do not exist as managed Knowledge Objects should be represented
through the document body, `domain`, or `tags` rather than through
`relationships`.

Relationship keys must use the controlled vocabulary defined by the
Relationship Model:

${fence}yaml
relationships:
  references:
  governs:
  depends_on:
  extends:
  supports:
$fence

Inverse descriptions such as "is governed by" describe how a canonical
relationship may be read from the opposite direction. They are not separate
metadata keys.

Use `governs` in the authoritative source object rather than introducing an
unsupported `governed_by` field.

The relationship model is defined in:

${fence}text
docs/architecture/04-relationship-model.md
$fence

Relationships should be omitted when they do not provide useful context.
"@

    $replacementCount = [regex]::Matches(
        $updatedContent,
        $relationshipPattern
    ).Count

    if ($replacementCount -ne 1) {
        throw (
            "Expected one relationship guidance block, but found " +
            "$replacementCount."
        )
    }

    $updatedContent = [regex]::Replace(
        $updatedContent,
        $relationshipPattern,
        $relationshipReplacement
    )
}

# ------------------------------------------------------------
# Final-state validation.
# ------------------------------------------------------------

$requiredText = @(
    "architecture handbook documents while",
    "### Architecture Handbook Requirements",
    "Relationship targets must use stable Knowledge Object IDs.",
    "unsupported `governed_by` field",
    "canonical_path:"
)

foreach ($requiredValue in $requiredText) {
    if (-not $updatedContent.Contains($requiredValue)) {
        throw "Final validation failed: $requiredValue"
    }
}

if ($updatedContent.Contains("architecture handbook documentswhile")) {
    throw "The documentation typo remains."
}

if ($updatedContent -eq $content) {
    Write-Host ""
    Write-Host "Metadata Standard v1 is already in the expected state."
    exit 0
}

Write-Utf8WithoutBom `
    -Path $metadataStandardPath `
    -Content $updatedContent

Write-Host ""
Write-Host "Metadata Standard v1 amendments completed."
Write-Host "File updated:"
Write-Host "  docs\architecture\03-metadata-standard.md"