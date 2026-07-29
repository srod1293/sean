Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$ArchitectureDirectory = Join-Path $RepositoryRoot "docs\architecture"
$ReportDirectory = Join-Path $RepositoryRoot "reports\architecture-review"

$RequiredFields = @(
    "id",
    "object_type",
    "title",
    "status"
)

$AllowedStatuses = @(
    "draft",
    "review",
    "approved",
    "published",
    "archived"
)

$RecognizedObjectTypes = @(
    "architecture",
    "standard",
    "framework",
    "guide",
    "template",
    "prompt",
    "source-note",
    "learning-record",
    "reference",
    "index",
    "architecture-standard",
    "architecture-index"
)

$RelationshipTypes = @(
    "references",
    "governs",
    "implements",
    "extends",
    "derived_from",
    "supports",
    "related_to",
    "supersedes",
    "superseded_by"
)

function Get-FrontMatter {
    param(
        [Parameter(Mandatory)]
        [string]$Path
    )

    $Lines = Get-Content -LiteralPath $Path

    if ($Lines.Count -eq 0 -or $Lines[0].Trim() -ne "---") {
        return $null
    }

    $ClosingIndex = $null

    for ($Index = 1; $Index -lt $Lines.Count; $Index++) {
        if ($Lines[$Index].Trim() -eq "---") {
            $ClosingIndex = $Index
            break
        }
    }

    if ($null -eq $ClosingIndex) {
        return $null
    }

    return @{
        Lines = $Lines[1..($ClosingIndex - 1)]
    }
}

function Get-ScalarMetadata {
    param(
        [Parameter(Mandatory)]
        [string[]]$FrontMatterLines
    )

    $Metadata = @{}

    foreach ($Line in $FrontMatterLines) {
        if ($Line -match '^(?<key>[a-zA-Z0-9_-]+):\s*(?<value>.*)$') {
            $Key = $Matches["key"]
            $Value = $Matches["value"].Trim()

            if ($Value.Length -gt 0) {
                $Value = $Value.Trim('"').Trim("'")
                $Metadata[$Key] = $Value
            }
        }
    }

    return $Metadata
}

function Get-RelationshipTargets {
    param(
        [Parameter(Mandatory)]
        [string[]]$FrontMatterLines
    )

    $Results = @()
    $InsideRelationships = $false
    $CurrentRelationship = $null

    foreach ($Line in $FrontMatterLines) {
        if ($Line -match '^relationships:\s*$') {
            $InsideRelationships = $true
            $CurrentRelationship = $null
            continue
        }

        if (-not $InsideRelationships) {
            continue
        }

        if ($Line -match '^[a-zA-Z0-9_-]+:\s*') {
            break
        }

        if ($Line -match '^\s{2}(?<relationship>[a-z0-9_-]+):\s*$') {
            $CurrentRelationship = $Matches["relationship"]
            continue
        }

        if (
            $null -ne $CurrentRelationship -and
            $Line -match '^\s{4}-\s*(?<target>.+?)\s*$'
        ) {
            $Results += [PSCustomObject]@{
                Relationship = $CurrentRelationship
                Target = $Matches["target"].Trim().Trim('"').Trim("'")
            }
        }
    }

    return $Results
}

if (-not (Test-Path -LiteralPath $ArchitectureDirectory)) {
    throw "Architecture directory not found: $ArchitectureDirectory"
}

New-Item -ItemType Directory -Path $ReportDirectory -Force | Out-Null

$ArchitectureFiles = Get-ChildItem `
    -LiteralPath $ArchitectureDirectory `
    -Filter "*.md" `
    -File |
    Sort-Object Name

if ($ArchitectureFiles.Count -eq 0) {
    throw "No Markdown files found in $ArchitectureDirectory"
}

$DocumentResults = @()
$RelationshipResults = @()
$Issues = @()

foreach ($File in $ArchitectureFiles) {
    $RelativePath = $File.FullName.Substring($RepositoryRoot.Length + 1)
    $CanonicalRelativePath = $RelativePath.Replace("\", "/")

    $FrontMatter = Get-FrontMatter -Path $File.FullName

    if ($null -eq $FrontMatter) {
        $Issues += [PSCustomObject]@{
            Severity = "error"
            File = $CanonicalRelativePath
            Field = "front_matter"
            Issue = "Missing or malformed YAML front matter."
            Value = ""
        }

        continue
    }

    $Metadata = Get-ScalarMetadata -FrontMatterLines $FrontMatter.Lines

    foreach ($Field in $RequiredFields) {
        if (
            -not $Metadata.ContainsKey($Field) -or
            [string]::IsNullOrWhiteSpace($Metadata[$Field])
        ) {
            $Issues += [PSCustomObject]@{
                Severity = "error"
                File = $CanonicalRelativePath
                Field = $Field
                Issue = "Required metadata field is missing or empty."
                Value = ""
            }
        }
    }

    $Id = if ($Metadata.ContainsKey("id")) { $Metadata["id"] } else { "" }
    $ObjectType = if ($Metadata.ContainsKey("object_type")) { $Metadata["object_type"] } else { "" }
    $Title = if ($Metadata.ContainsKey("title")) { $Metadata["title"] } else { "" }
    $Status = if ($Metadata.ContainsKey("status")) { $Metadata["status"] } else { "" }
    $Owner = if ($Metadata.ContainsKey("owner")) { $Metadata["owner"] } else { "" }
    $Version = if ($Metadata.ContainsKey("version")) { $Metadata["version"] } else { "" }
    $CanonicalPath = if ($Metadata.ContainsKey("canonical_path")) { $Metadata["canonical_path"] } else { "" }

    if (
        -not [string]::IsNullOrWhiteSpace($Status) -and
        $Status -cne $Status.ToLowerInvariant()
    ) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $CanonicalRelativePath
            Field = "status"
            Issue = "Lifecycle status should use lowercase."
            Value = $Status
        }
    }

    if (
        -not [string]::IsNullOrWhiteSpace($Status) -and
        $AllowedStatuses -notcontains $Status.ToLowerInvariant()
    ) {
        $Issues += [PSCustomObject]@{
            Severity = "error"
            File = $CanonicalRelativePath
            Field = "status"
            Issue = "Lifecycle status is not recognized."
            Value = $Status
        }
    }

    if (
        -not [string]::IsNullOrWhiteSpace($ObjectType) -and
        $RecognizedObjectTypes -notcontains $ObjectType
    ) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $CanonicalRelativePath
            Field = "object_type"
            Issue = "Object type is not in the currently recognized vocabulary."
            Value = $ObjectType
        }
    }

    if ([string]::IsNullOrWhiteSpace($Owner)) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $CanonicalRelativePath
            Field = "owner"
            Issue = "Recommended owner metadata is absent."
            Value = ""
        }
    }

    if ([string]::IsNullOrWhiteSpace($Version)) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $CanonicalRelativePath
            Field = "version"
            Issue = "Recommended version metadata is absent."
            Value = ""
        }
    }

    if ([string]::IsNullOrWhiteSpace($CanonicalPath)) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $CanonicalRelativePath
            Field = "canonical_path"
            Issue = "Recommended canonical path metadata is absent."
            Value = ""
        }
    }
    elseif ($CanonicalPath -ne $CanonicalRelativePath) {
        $Issues += [PSCustomObject]@{
            Severity = "error"
            File = $CanonicalRelativePath
            Field = "canonical_path"
            Issue = "Canonical path does not match the file location."
            Value = $CanonicalPath
        }
    }

    $DocumentResults += [PSCustomObject]@{
        File = $CanonicalRelativePath
        Id = $Id
        ObjectType = $ObjectType
        Title = $Title
        Status = $Status
        Owner = $Owner
        Version = $Version
        CanonicalPath = $CanonicalPath
    }

    $Relationships = Get-RelationshipTargets -FrontMatterLines $FrontMatter.Lines

    foreach ($Relationship in $Relationships) {
        $RelationshipResults += [PSCustomObject]@{
            File = $CanonicalRelativePath
            SourceId = $Id
            Relationship = $Relationship.Relationship
            Target = $Relationship.Target
        }

        if ($RelationshipTypes -notcontains $Relationship.Relationship) {
            $Issues += [PSCustomObject]@{
                Severity = "warning"
                File = $CanonicalRelativePath
                Field = "relationships.$($Relationship.Relationship)"
                Issue = "Relationship type is not recognized."
                Value = $Relationship.Target
            }
        }
    }
}

$KnownIds = $DocumentResults.Id |
    Where-Object { -not [string]::IsNullOrWhiteSpace($_) }

$DuplicateIds = $DocumentResults |
    Where-Object { -not [string]::IsNullOrWhiteSpace($_.Id) } |
    Group-Object Id |
    Where-Object Count -gt 1

foreach ($Duplicate in $DuplicateIds) {
    foreach ($Item in $Duplicate.Group) {
        $Issues += [PSCustomObject]@{
            Severity = "error"
            File = $Item.File
            Field = "id"
            Issue = "Duplicate stable ID."
            Value = $Item.Id
        }
    }
}

foreach ($Relationship in $RelationshipResults) {
    if ($Relationship.Target -eq $Relationship.SourceId) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $Relationship.File
            Field = "relationships.$($Relationship.Relationship)"
            Issue = "Object references itself."
            Value = $Relationship.Target
        }
    }

    $LooksLikeStableId = $Relationship.Target -match '^[A-Z0-9]+(?:-[A-Z0-9]+)+$'

    if (-not $LooksLikeStableId) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $Relationship.File
            Field = "relationships.$($Relationship.Relationship)"
            Issue = "Relationship target is not formatted as a stable ID."
            Value = $Relationship.Target
        }

        continue
    }

    if ($KnownIds -notcontains $Relationship.Target) {
        $Issues += [PSCustomObject]@{
            Severity = "warning"
            File = $Relationship.File
            Field = "relationships.$($Relationship.Relationship)"
            Issue = "Relationship target does not resolve within the Architecture Handbook."
            Value = $Relationship.Target
        }
    }
}

$DocumentsCsv = Join-Path $ReportDirectory "architecture-metadata-inventory.csv"
$RelationshipsCsv = Join-Path $ReportDirectory "architecture-relationship-inventory.csv"
$IssuesCsv = Join-Path $ReportDirectory "architecture-review-findings.csv"
$SummaryMarkdown = Join-Path $ReportDirectory "architecture-review-summary.md"

$DocumentResults |
    Export-Csv -LiteralPath $DocumentsCsv -NoTypeInformation -Encoding UTF8

$RelationshipResults |
    Export-Csv -LiteralPath $RelationshipsCsv -NoTypeInformation -Encoding UTF8

$Issues |
    Sort-Object Severity, File, Field |
    Export-Csv -LiteralPath $IssuesCsv -NoTypeInformation -Encoding UTF8

$ErrorCount = @($Issues | Where-Object Severity -eq "error").Count
$WarningCount = @($Issues | Where-Object Severity -eq "warning").Count
$InfoCount = @($Issues | Where-Object Severity -eq "info").Count

$StatusSummary = $DocumentResults |
    Group-Object { $_.Status.ToLowerInvariant() } |
    Sort-Object Name

$SummaryLines = @(
    "# Architecture Metadata and Lifecycle Review"
    ""
    "Generated: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
    ""
    "## Scope"
    ""
    "- Architecture directory: ``docs/architecture/``"
    "- Markdown documents reviewed: $($DocumentResults.Count)"
    "- Relationships reviewed: $($RelationshipResults.Count)"
    ""
    "## Findings"
    ""
    "- Errors: $ErrorCount"
    "- Warnings: $WarningCount"
    "- Informational findings: $InfoCount"
    ""
    "## Lifecycle Summary"
    ""
    "| Status | Documents |"
    "|---|---:|"
)

foreach ($Group in $StatusSummary) {
    $DisplayName = if ([string]::IsNullOrWhiteSpace($Group.Name)) {
        "(empty)"
    }
    else {
        $Group.Name
    }

    $SummaryLines += "| $DisplayName | $($Group.Count) |"
}

$SummaryLines += @(
    ""
    "## Generated Reports"
    ""
    "- ``architecture-metadata-inventory.csv``"
    "- ``architecture-relationship-inventory.csv``"
    "- ``architecture-review-findings.csv``"
    ""
    "## Interpretation"
    ""
    "This report is an automated consistency check."
    ""
    "Warnings do not automatically require changes."
)

Set-Content `
    -LiteralPath $SummaryMarkdown `
    -Value $SummaryLines `
    -Encoding UTF8

Write-Host ""
Write-Host "Architecture review completed." -ForegroundColor Green
Write-Host ""
Write-Host "Documents reviewed: $($DocumentResults.Count)"
Write-Host "Relationships reviewed: $($RelationshipResults.Count)"
Write-Host "Errors: $ErrorCount"
Write-Host "Warnings: $WarningCount"
Write-Host "Information: $InfoCount"
Write-Host ""
Write-Host "Reports created under:"
Write-Host $ReportDirectory
Write-Host ""
