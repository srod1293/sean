<#
.SYNOPSIS
Creates a preliminary README decision sheet from the repository inventory.

.DESCRIPTION
Classifies README candidates as Required, Recommended, Review Existing,
Optional, or Unnecessary.

This script only creates reports. It does not create, modify, or overwrite
repository README files.
#>

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$StrategyDirectory = Join-Path $RepositoryRoot "reports\readme-strategy"
$PlanPath = Join-Path $StrategyDirectory "readme-implementation-plan.csv"

$DecisionCsvPath = Join-Path `
    $StrategyDirectory `
    "readme-decision-sheet.csv"

$DecisionMarkdownPath = Join-Path `
    $StrategyDirectory `
    "readme-decision-summary.md"

if (-not (Test-Path -LiteralPath $PlanPath)) {
    throw "README implementation plan not found: $PlanPath"
}

function Get-PathDepth {
    param(
        [Parameter(Mandatory)]
        [string]$Path
    )

    if ($Path -eq ".") {
        return 0
    }

    return @($Path -split "/").Count
}

function Get-PreliminaryDecision {
    param(
        [Parameter(Mandatory)]
        [pscustomobject]$Candidate
    )

    $Path = $Candidate.Path
    $Depth = Get-PathDepth -Path $Path
    $HasReadme = $Candidate.HasReadme -eq "True"
    $MarkdownCount = [int]$Candidate.DirectMarkdownFiles
    $ChildCount = [int]$Candidate.ChildDirectories

    $RequiredPaths = @(
        ".",
        "docs",
        "docs/architecture",
        "docs/ai-platforms",
        "docs/career-development",
        "templates",
        "scripts",
        "tools"
    )

    $TechnicalLeafNames = @(
        "scripts",
        "src",
        "lib",
        "tests",
        "test",
        "fixtures",
        "examples",
        "assets",
        "images",
        "css",
        "js"
    )

    $LeafName = if ($Path -eq ".") {
        "."
    }
    else {
        ($Path -split "/")[-1]
    }

    if ($HasReadme) {
        return @{
            Decision = "Review Existing"
            Rationale = "A README already exists and should be checked for alignment with the navigation standard."
        }
    }

    if ($RequiredPaths -contains $Path) {
        return @{
            Decision = "Required"
            Rationale = "Major repository or knowledge-domain entry point."
        }
    }

    if (
        $Depth -ge 4 -and
        $TechnicalLeafNames -contains $LeafName.ToLowerInvariant()
    ) {
        return @{
            Decision = "Unnecessary"
            Rationale = "Deep technical leaf directory that should normally be documented by its parent area."
        }
    }

    if ($Depth -ge 5 -and $ChildCount -eq 0) {
        return @{
            Decision = "Unnecessary"
            Rationale = "Deep leaf directory with limited independent navigation value."
        }
    }

    if ($ChildCount -ge 3) {
        return @{
            Decision = "Recommended"
            Rationale = "Contains several child areas and would benefit from local navigation."
        }
    }

    if ($MarkdownCount -ge 3) {
        return @{
            Decision = "Recommended"
            Rationale = "Contains several Markdown knowledge objects that need context and navigation."
        }
    }

    if ($MarkdownCount -ge 1 -and $ChildCount -ge 1) {
        return @{
            Decision = "Recommended"
            Rationale = "Combines knowledge files and child directories."
        }
    }

    return @{
        Decision = "Optional"
        Rationale = "Limited structural need; include only when the directory has a distinct purpose."
    }
}

$Candidates = Import-Csv -LiteralPath $PlanPath

$DecisionSheet = foreach ($Candidate in $Candidates) {
    $Classification = Get-PreliminaryDecision -Candidate $Candidate

    [PSCustomObject]@{
        Path                = $Candidate.Path
        ExistingReadme      = $Candidate.HasReadme
        Priority            = $Candidate.Priority
        DirectMarkdownFiles = $Candidate.DirectMarkdownFiles
        ChildDirectories    = $Candidate.ChildDirectories
        PreliminaryDecision = $Classification.Decision
        DecisionRationale   = $Classification.Rationale
        ApprovedDecision    = ""
        ReviewerNotes       = ""
    }
}

$DecisionOrder = @{
    "Required"        = 1
    "Recommended"     = 2
    "Review Existing" = 3
    "Optional"        = 4
    "Unnecessary"     = 5
}

$DecisionSheet = $DecisionSheet |
    Sort-Object `
        @{
            Expression = {
                $DecisionOrder[$_.PreliminaryDecision]
            }
        },
        Path

$DecisionSheet |
    Export-Csv `
        -LiteralPath $DecisionCsvPath `
        -NoTypeInformation `
        -Encoding UTF8

$Groups = $DecisionSheet |
    Group-Object PreliminaryDecision |
    Sort-Object {
        $DecisionOrder[$_.Name]
    }

$SummaryLines = @(
    "# README Decision Summary"
    ""
    "Generated: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
    ""
    "## Purpose"
    ""
    "This report converts the structural README inventory into a conservative preliminary decision set."
    ""
    "No README files were created or modified."
    ""
    "## Decision Totals"
    ""
    "| Decision | Count |"
    "|---|---:|"
)

foreach ($Group in $Groups) {
    $SummaryLines += "| $($Group.Name) | $($Group.Count) |"
}

foreach ($Group in $Groups) {
    $SummaryLines += @(
        ""
        "## $($Group.Name)"
        ""
        "| Path | Markdown Files | Child Directories | Rationale |"
        "|---|---:|---:|---|"
    )

    foreach ($Item in $Group.Group) {
        $SummaryLines += "| ``$($Item.Path)`` | $($Item.DirectMarkdownFiles) | $($Item.ChildDirectories) | $($Item.DecisionRationale) |"
    }
}

$SummaryLines += @(
    ""
    "## Review Requirement"
    ""
    "The preliminary classifications are recommendations, not final approvals."
    ""
    "Only locations approved after review should be included in the README implementation script."
)

Set-Content `
    -LiteralPath $DecisionMarkdownPath `
    -Value $SummaryLines `
    -Encoding UTF8

Write-Host ""
Write-Host "README decision sheet completed." -ForegroundColor Green
Write-Host ""
Write-Host "Candidates classified: $($DecisionSheet.Count)"

foreach ($Group in $Groups) {
    Write-Host "$($Group.Name): $($Group.Count)"
}

Write-Host ""
Write-Host "Decision sheet:"
Write-Host $DecisionCsvPath
Write-Host ""
Write-Host "Decision summary:"
Write-Host $DecisionMarkdownPath
Write-Host ""
