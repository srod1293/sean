<#
.SYNOPSIS
Builds a repository README inventory and preliminary implementation plan.

.DESCRIPTION
This script is read-only with respect to existing repository content.

It scans repository directories, identifies existing README files, measures
directory contents, assigns an initial README priority, and creates review
reports under reports/readme-strategy/.

Excluded directories include Git internals, virtual environments, caches,
generated outputs, and dependency folders.
#>

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$ReportDirectory = Join-Path $RepositoryRoot "reports\readme-strategy"

$ExcludedDirectoryNames = @(
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".vscode",
    "build",
    "dist",
    "generated",
    "exports",
    "reports"
)

$ExcludedPathPrefixes = @(
    ".git/",
    ".venv/",
    "venv/",
    "node_modules/",
    "build/",
    "dist/",
    "generated/",
    "exports/",
    "reports/"
)

function Convert-ToRepositoryPath {
    param(
        [Parameter(Mandatory)]
        [string]$FullPath
    )

    if ($FullPath -eq $RepositoryRoot) {
        return "."
    }

    return $FullPath.Substring($RepositoryRoot.Length + 1).Replace("\", "/")
}

function Test-IsExcludedPath {
    param(
        [Parameter(Mandatory)]
        [string]$RepositoryPath
    )

    if ($RepositoryPath -eq ".") {
        return $false
    }

    foreach ($Prefix in $ExcludedPathPrefixes) {
        if (
            $RepositoryPath -eq $Prefix.TrimEnd("/") -or
            $RepositoryPath.StartsWith($Prefix, [System.StringComparison]::OrdinalIgnoreCase)
        ) {
            return $true
        }
    }

    $Segments = $RepositoryPath -split "/"

    foreach ($Segment in $Segments) {
        if ($ExcludedDirectoryNames -contains $Segment) {
            return $true
        }
    }

    return $false
}

function Get-ReadmeClassification {
    param(
        [Parameter(Mandatory)]
        [string]$RepositoryPath,

        [Parameter(Mandatory)]
        [bool]$HasReadme,

        [Parameter(Mandatory)]
        [int]$DirectMarkdownFiles,

        [Parameter(Mandatory)]
        [int]$DirectFiles,

        [Parameter(Mandatory)]
        [int]$ChildDirectories
    )

    $TopLevelStrategicPaths = @(
        ".",
        "docs",
        "docs/architecture",
        "docs/ai-platforms",
        "docs/career-development",
        "templates",
        "scripts",
        "tools",
        "assets",
        ".github"
    )

    if ($HasReadme) {
        return @{
            Priority = "existing"
            Action   = "review-existing"
            Reason   = "README already exists and should be assessed for alignment."
        }
    }

    if ($TopLevelStrategicPaths -contains $RepositoryPath) {
        return @{
            Priority = "high"
            Action   = "create"
            Reason   = "Strategic repository entry point."
        }
    }

    if ($ChildDirectories -ge 3) {
        return @{
            Priority = "high"
            Action   = "create"
            Reason   = "Directory contains multiple child areas and needs navigation."
        }
    }

    if ($DirectMarkdownFiles -ge 3) {
        return @{
            Priority = "medium"
            Action   = "create"
            Reason   = "Directory contains several Markdown knowledge files."
        }
    }

    if ($DirectMarkdownFiles -ge 1 -and $ChildDirectories -ge 1) {
        return @{
            Priority = "medium"
            Action   = "consider"
            Reason   = "Directory combines content files and child navigation."
        }
    }

    if ($DirectFiles -eq 0 -and $ChildDirectories -eq 0) {
        return @{
            Priority = "none"
            Action   = "no-readme"
            Reason   = "Empty directory."
        }
    }

    if ($DirectFiles -le 2 -and $ChildDirectories -eq 0) {
        return @{
            Priority = "low"
            Action   = "optional"
            Reason   = "Small leaf directory with limited navigation value."
        }
    }

    return @{
        Priority = "low"
        Action   = "consider"
        Reason   = "Review manually based on content purpose."
    }
}

if (-not (Test-Path -LiteralPath $RepositoryRoot)) {
    throw "Repository root could not be resolved."
}

New-Item -ItemType Directory -Path $ReportDirectory -Force | Out-Null

$Directories = @(
    Get-Item -LiteralPath $RepositoryRoot
)

$Directories += Get-ChildItem `
    -LiteralPath $RepositoryRoot `
    -Directory `
    -Recurse `
    -Force |
    Where-Object {
        $RepositoryPath = Convert-ToRepositoryPath -FullPath $_.FullName
        -not (Test-IsExcludedPath -RepositoryPath $RepositoryPath)
    }

$Inventory = foreach ($Directory in ($Directories | Sort-Object FullName)) {
    $RepositoryPath = Convert-ToRepositoryPath -FullPath $Directory.FullName

    if (Test-IsExcludedPath -RepositoryPath $RepositoryPath) {
        continue
    }

    $DirectFiles = @(
        Get-ChildItem `
            -LiteralPath $Directory.FullName `
            -File `
            -Force `
            -ErrorAction SilentlyContinue
    )

    $DirectDirectories = @(
        Get-ChildItem `
            -LiteralPath $Directory.FullName `
            -Directory `
            -Force `
            -ErrorAction SilentlyContinue |
        Where-Object {
            $ChildPath = Convert-ToRepositoryPath -FullPath $_.FullName
            -not (Test-IsExcludedPath -RepositoryPath $ChildPath)
        }
    )

    $Readme = $DirectFiles |
        Where-Object { $_.Name -ieq "README.md" } |
        Select-Object -First 1

    $MarkdownFiles = @(
        $DirectFiles |
        Where-Object {
            $_.Extension -ieq ".md" -and
            $_.Name -ine "README.md"
        }
    )

    $Classification = Get-ReadmeClassification `
        -RepositoryPath $RepositoryPath `
        -HasReadme ($null -ne $Readme) `
        -DirectMarkdownFiles $MarkdownFiles.Count `
        -DirectFiles $DirectFiles.Count `
        -ChildDirectories $DirectDirectories.Count

    [PSCustomObject]@{
        Path                = $RepositoryPath
        HasReadme           = ($null -ne $Readme)
        ReadmePath          = if ($null -ne $Readme) {
            Convert-ToRepositoryPath -FullPath $Readme.FullName
        }
        else {
            ""
        }
        DirectFiles         = $DirectFiles.Count
        DirectMarkdownFiles = $MarkdownFiles.Count
        ChildDirectories    = $DirectDirectories.Count
        Priority            = $Classification.Priority
        RecommendedAction   = $Classification.Action
        Reason              = $Classification.Reason
    }
}

$InventoryCsv = Join-Path $ReportDirectory "readme-directory-inventory.csv"
$PlanCsv = Join-Path $ReportDirectory "readme-implementation-plan.csv"
$SummaryMarkdown = Join-Path $ReportDirectory "readme-strategy-summary.md"

$Inventory |
    Export-Csv `
        -LiteralPath $InventoryCsv `
        -NoTypeInformation `
        -Encoding UTF8

$ImplementationPlan = $Inventory |
    Where-Object {
        $_.RecommendedAction -in @(
            "create",
            "review-existing",
            "consider"
        )
    } |
    Sort-Object `
        @{ Expression = {
            switch ($_.Priority) {
                "high"     { 1 }
                "existing" { 2 }
                "medium"   { 3 }
                "low"      { 4 }
                default    { 5 }
            }
        }},
        Path

$ImplementationPlan |
    Export-Csv `
        -LiteralPath $PlanCsv `
        -NoTypeInformation `
        -Encoding UTF8

$ExistingCount = @($Inventory | Where-Object HasReadme).Count
$CreateCount = @(
    $Inventory |
    Where-Object RecommendedAction -eq "create"
).Count
$ConsiderCount = @(
    $Inventory |
    Where-Object RecommendedAction -eq "consider"
).Count
$OptionalCount = @(
    $Inventory |
    Where-Object RecommendedAction -eq "optional"
).Count
$NoReadmeCount = @(
    $Inventory |
    Where-Object RecommendedAction -eq "no-readme"
).Count

$HighPriorityItems = $ImplementationPlan |
    Where-Object Priority -eq "high"

$ExistingItems = $ImplementationPlan |
    Where-Object RecommendedAction -eq "review-existing"

$SummaryLines = @(
    "# Repository README Strategy Inventory"
    ""
    "Generated: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
    ""
    "## Scope"
    ""
    "- Repository root: ``$RepositoryRoot``"
    "- Directories reviewed: $($Inventory.Count)"
    "- Existing README files: $ExistingCount"
    "- Recommended new README files: $CreateCount"
    "- Directories requiring manual consideration: $ConsiderCount"
    "- Optional README candidates: $OptionalCount"
    "- Directories where a README is not recommended: $NoReadmeCount"
    ""
    "## Preliminary README Roles"
    ""
    "Repository README files should generally serve one of four roles:"
    ""
    "1. **Repository entry point** — explains the repository's purpose and primary navigation."
    "2. **Domain index** — introduces a stable knowledge domain and its key content."
    "3. **Content-family index** — explains a recurring object family such as training, templates, prompts, or source notes."
    "4. **Tool or implementation guide** — explains setup, operation, maintenance, or contribution expectations for executable tooling."
    ""
    "## High-Priority README Candidates"
    ""
    "| Path | Current State | Recommended Action | Reason |"
    "|---|---|---|---|"
)

foreach ($Item in $HighPriorityItems) {
    $CurrentState = if ($Item.HasReadme) {
        "Existing"
    }
    else {
        "Missing"
    }

    $SummaryLines += "| ``$($Item.Path)`` | $CurrentState | $($Item.RecommendedAction) | $($Item.Reason) |"
}

$SummaryLines += @(
    ""
    "## Existing README Files Requiring Review"
    ""
    "| Path | Direct Markdown Files | Child Directories |"
    "|---|---:|---:|"
)

foreach ($Item in $ExistingItems) {
    $SummaryLines += "| ``$($Item.ReadmePath)`` | $($Item.DirectMarkdownFiles) | $($Item.ChildDirectories) |"
}

$SummaryLines += @(
    ""
    "## Proposed README Minimum Structure"
    ""
    "A maintained navigation README should normally include:"
    ""
    "1. Purpose"
    "2. Scope"
    "3. Contents or navigation"
    "4. How to use this area"
    "5. Maintenance guidance"
    "6. Related repository areas"
    ""
    "Additional sections should be added only when useful for that directory."
    ""
    "## Generated Reports"
    ""
    "- ``readme-directory-inventory.csv``"
    "- ``readme-implementation-plan.csv``"
    ""
    "## Important Limitation"
    ""
    "The priorities in this report are based on repository structure and file counts. They are preliminary recommendations and must be reviewed against the actual purpose of each directory before README files are created or changed."
)

Set-Content `
    -LiteralPath $SummaryMarkdown `
    -Value $SummaryLines `
    -Encoding UTF8

Write-Host ""
Write-Host "README strategy inventory completed." -ForegroundColor Green
Write-Host ""
Write-Host "Directories reviewed: $($Inventory.Count)"
Write-Host "Existing README files: $ExistingCount"
Write-Host "Recommended new README files: $CreateCount"
Write-Host "Manual consideration: $ConsiderCount"
Write-Host "Optional candidates: $OptionalCount"
Write-Host "No README recommended: $NoReadmeCount"
Write-Host ""
Write-Host "Reports created under:"
Write-Host $ReportDirectory
Write-Host ""
