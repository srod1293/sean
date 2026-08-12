$ErrorActionPreference = "Stop"

# -------------------------------------------------------------------
# Career Development GPT v2.2 — Project 1 Validation
#
# Run this script from the root of the local Git repository.
#
# This script:
# - makes no repository changes;
# - does not delete files;
# - does not stage, commit, or push;
# - reports PASS, WARNING, and FAIL results;
# - returns exit code 1 when blocking failures are found.
# -------------------------------------------------------------------

$RepositoryRoot = (Get-Location).Path
$CareerRoot = Join-Path $RepositoryRoot "docs\career-development"

$Paths = @{
    CareerReadme = Join-Path $CareerRoot "README.md"

    KnowledgeFolder = Join-Path $CareerRoot "knowledge"
    KnowledgeReadme = Join-Path $CareerRoot "knowledge\README.md"
    KnowledgeFile = Join-Path `
        $CareerRoot `
        "knowledge\career-development-log-knowledge-file-v2.2.md"

    BehaviorFolder = Join-Path $CareerRoot "behavior"
    BehaviorReadme = Join-Path $CareerRoot "behavior\README.md"

    TrainingFolder = Join-Path $CareerRoot "training"
    AppliedLearningFolder = Join-Path $CareerRoot "applied-learning"
    CertificationsFolder = Join-Path $CareerRoot "certifications"
    SourceNotesFolder = Join-Path $CareerRoot "source-notes"

    CareerLog = Join-Path $CareerRoot "career-development-log.md"
    SkillsIndex = Join-Path $CareerRoot "skills-index.md"
    GoalsPlan = Join-Path $CareerRoot "goals-and-development-plan.md"

    ReleaseNotes = Join-Path `
        $CareerRoot `
        "career-development-gpt-v2.2-release-notes.md"
}

$script:PassCount = 0
$script:WarningCount = 0
$script:FailCount = 0
$script:Results = New-Object System.Collections.Generic.List[object]

function Add-Result {
    param(
        [Parameter(Mandatory = $true)]
        [ValidateSet("PASS", "WARNING", "FAIL")]
        [string]$Status,

        [Parameter(Mandatory = $true)]
        [string]$Check,

        [Parameter(Mandatory = $true)]
        [string]$Details
    )

    switch ($Status) {
        "PASS" {
            $script:PassCount++
            $symbol = "[PASS]"
            $foregroundColor = "Green"
        }

        "WARNING" {
            $script:WarningCount++
            $symbol = "[WARN]"
            $foregroundColor = "Yellow"
        }

        "FAIL" {
            $script:FailCount++
            $symbol = "[FAIL]"
            $foregroundColor = "Red"
        }
    }

    $script:Results.Add(
        [PSCustomObject]@{
            Status = $Status
            Check = $Check
            Details = $Details
        }
    )

    Write-Host "$symbol $Check" -ForegroundColor $foregroundColor
    Write-Host "       $Details"
}

function Test-RequiredPath {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Name,

        [Parameter(Mandatory = $true)]
        [string]$Path,

        [ValidateSet("File", "Directory")]
        [string]$Type
    )

    if (-not (Test-Path $Path)) {
        Add-Result `
            -Status "FAIL" `
            -Check "$Name exists" `
            -Details "Missing required $Type`: $Path"

        return $false
    }

    $item = Get-Item $Path

    if ($Type -eq "File" -and $item.PSIsContainer) {
        Add-Result `
            -Status "FAIL" `
            -Check "$Name is a file" `
            -Details "Expected a file but found a directory: $Path"

        return $false
    }

    if ($Type -eq "Directory" -and -not $item.PSIsContainer) {
        Add-Result `
            -Status "FAIL" `
            -Check "$Name is a directory" `
            -Details "Expected a directory but found a file: $Path"

        return $false
    }

    Add-Result `
        -Status "PASS" `
        -Check "$Name exists" `
        -Details $Path

    return $true
}

function Get-FileText {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    if (-not (Test-Path $Path -PathType Leaf)) {
        return $null
    }

    return Get-Content -Path $Path -Raw
}

function Test-TextContains {
    param(
        [Parameter(Mandatory = $true)]
        [string]$CheckName,

        [Parameter(Mandatory = $true)]
        [string]$Path,

        [Parameter(Mandatory = $true)]
        [string[]]$RequiredStrings
    )

    $content = Get-FileText -Path $Path

    if ($null -eq $content) {
        Add-Result `
            -Status "FAIL" `
            -Check $CheckName `
            -Details "Could not inspect missing file: $Path"

        return
    }

    $missing = @()

    foreach ($requiredString in $RequiredStrings) {
        if (-not $content.Contains($requiredString)) {
            $missing += $requiredString
        }
    }

    if ($missing.Count -eq 0) {
        Add-Result `
            -Status "PASS" `
            -Check $CheckName `
            -Details "All required content was found in $Path"
    }
    else {
        Add-Result `
            -Status "FAIL" `
            -Check $CheckName `
            -Details ("Missing required content: " + ($missing -join "; "))
    }
}

function Get-YamlFrontMatter {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $content = Get-FileText -Path $Path

    if ($null -eq $content) {
        return $null
    }

    $pattern = "(?s)\A---\s*\r?\n(.*?)\r?\n---"
    $match = [regex]::Match($content, $pattern)

    if (-not $match.Success) {
        return $null
    }

    return $match.Groups[1].Value
}

function Test-YamlFields {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Name,

        [Parameter(Mandatory = $true)]
        [string]$Path,

        [Parameter(Mandatory = $true)]
        [string[]]$RequiredFields
    )

    $yaml = Get-YamlFrontMatter -Path $Path

    if ($null -eq $yaml) {
        Add-Result `
            -Status "FAIL" `
            -Check "$Name YAML front matter" `
            -Details "No valid opening YAML front matter block was found in $Path"

        return
    }

    $missing = @()

    foreach ($field in $RequiredFields) {
        $pattern = "(?m)^\s*" + [regex]::Escape($field) + "\s*:"

        if ($yaml -notmatch $pattern) {
            $missing += $field
        }
    }

    if ($missing.Count -eq 0) {
        Add-Result `
            -Status "PASS" `
            -Check "$Name YAML fields" `
            -Details ("Required fields found: " + ($RequiredFields -join ", "))
    }
    else {
        Add-Result `
            -Status "FAIL" `
            -Check "$Name YAML fields" `
            -Details ("Missing YAML fields: " + ($missing -join ", "))
    }
}

function Get-YamlValue {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Yaml,

        [Parameter(Mandatory = $true)]
        [string]$Field
    )

    $pattern = "(?m)^\s*" +
        [regex]::Escape($Field) +
        "\s*:\s*(.*?)\s*$"

    $match = [regex]::Match($Yaml, $pattern)

    if (-not $match.Success) {
        return $null
    }

    return $match.Groups[1].Value.Trim().Trim('"').Trim("'")
}

function Test-ReleaseState {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $content = Get-FileText -Path $Path
    $yaml = Get-YamlFrontMatter -Path $Path

    if ($null -eq $content -or $null -eq $yaml) {
        return
    }

    $id = Get-YamlValue -Yaml $yaml -Field "id"
    $status = Get-YamlValue -Yaml $yaml -Field "status"

    if ([string]::IsNullOrWhiteSpace($id) -or $id -eq "unknown") {
        Add-Result `
            -Status "WARNING" `
            -Check "Release notes repository ID" `
            -Details "The release-notes ID is blank or unknown. Final repository validation is still required."
    }
    else {
        Add-Result `
            -Status "PASS" `
            -Check "Release notes repository ID" `
            -Details "Release-notes ID is populated: $id"
    }

    if ($status -in @("needs-review", "draft", "unknown", "")) {
        Add-Result `
            -Status "WARNING" `
            -Check "Release notes lifecycle status" `
            -Details "Current status is '$status'. Project 1 should not be declared complete until the final acceptance test passes."
    }
    else {
        Add-Result `
            -Status "PASS" `
            -Check "Release notes lifecycle status" `
            -Details "Current release-notes status is '$status'."
    }

    if (
        $content -match "(?im)Raw Source Acceptance Test\s*\r?\n+\s*Status:\s*Pending"
    ) {
        Add-Result `
            -Status "WARNING" `
            -Check "Raw-source acceptance test" `
            -Details "Release notes still show the raw-source acceptance test as Pending."
    }
    elseif (
        $content -match "(?im)Raw Source Acceptance Test" -and
        $content -match "(?im)(Status:\s*(Passed|Complete|Completed)|Raw-source acceptance test passed)"
    ) {
        Add-Result `
            -Status "PASS" `
            -Check "Raw-source acceptance test" `
            -Details "Release notes indicate that the raw-source acceptance test passed."
    }
    else {
        Add-Result `
            -Status "WARNING" `
            -Check "Raw-source acceptance test" `
            -Details "The script could not confirm a clear Passed or Pending result from the release notes."
    }
}

function Test-BackupFiles {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Root
    )

    $backupFiles = @(
        Get-ChildItem `
            -Path $Root `
            -Recurse `
            -File `
            -ErrorAction SilentlyContinue |
        Where-Object {
            $_.Name -match "\.backup-\d{8}-\d{6}$" -or
            $_.Name -like "*.bak"
        }
    )

    if ($backupFiles.Count -eq 0) {
        Add-Result `
            -Status "PASS" `
            -Check "Generated backup files" `
            -Details "No generated backup files were found under $Root"
    }
    else {
        $relativeFiles = $backupFiles |
            ForEach-Object {
                $_.FullName.Substring($RepositoryRoot.Length + 1)
            }

        Add-Result `
            -Status "WARNING" `
            -Check "Generated backup files" `
            -Details (
                "$($backupFiles.Count) backup file(s) remain. " +
                "Review before committing: " +
                ($relativeFiles -join ", ")
            )
    }
}

function Test-GitRepository {
    if (-not (Test-Path (Join-Path $RepositoryRoot ".git"))) {
        Add-Result `
            -Status "FAIL" `
            -Check "Git repository root" `
            -Details "No .git directory found at $RepositoryRoot"

        return $false
    }

    Add-Result `
        -Status "PASS" `
        -Check "Git repository root" `
        -Details "Repository detected at $RepositoryRoot"

    return $true
}

function Test-GitBranch {
    $branch = (& git branch --show-current 2>$null).Trim()

    if ([string]::IsNullOrWhiteSpace($branch)) {
        Add-Result `
            -Status "FAIL" `
            -Check "Current Git branch" `
            -Details "Unable to determine the current branch."

        return
    }

    if ($branch -eq "main") {
        Add-Result `
            -Status "PASS" `
            -Check "Current Git branch" `
            -Details "Current branch is main."
    }
    else {
        Add-Result `
            -Status "WARNING" `
            -Check "Current Git branch" `
            -Details "Current branch is '$branch', not 'main'."
    }
}

function Test-GitRemote {
    $remote = (& git remote get-url origin 2>$null).Trim()

    if ([string]::IsNullOrWhiteSpace($remote)) {
        Add-Result `
            -Status "FAIL" `
            -Check "Git origin remote" `
            -Details "No origin remote was found."
    }
    else {
        Add-Result `
            -Status "PASS" `
            -Check "Git origin remote" `
            -Details $remote
    }
}

function Test-GitSync {
    & git fetch origin --quiet 2>$null

    if ($LASTEXITCODE -ne 0) {
        Add-Result `
            -Status "WARNING" `
            -Check "Git fetch" `
            -Details "Unable to fetch origin. Check your connection and authentication."

        return
    }

    $branch = (& git branch --show-current 2>$null).Trim()
    $upstreamOutput = @(
        & git for-each-ref `
            --format="%(upstream:short)" `
            "refs/heads/$branch" `
            2>$null
    )

    $upstream = ($upstreamOutput -join "").Trim()

    if (
        $LASTEXITCODE -ne 0 -or
        [string]::IsNullOrWhiteSpace($upstream)
    ) {
        $upstream = "origin/main"

        & git rev-parse --verify --quiet $upstream 2>$null | Out-Null

        if ($LASTEXITCODE -ne 0) {
            Add-Result `
                -Status "WARNING" `
                -Check "Git synchronization" `
                -Details "No upstream is configured, and origin/main could not be resolved for comparison."

            return
        }
    }

    $countsOutput = @(
        & git rev-list `
            --left-right `
            --count `
            "$upstream...HEAD" `
            2>$null
    )

    $counts = ($countsOutput -join "").Trim()

    if (
        $LASTEXITCODE -ne 0 -or
        $counts -notmatch "^\s*(\d+)\s+(\d+)\s*$"
    ) {
        Add-Result `
            -Status "WARNING" `
            -Check "Git synchronization" `
            -Details "Unable to calculate ahead/behind status against $upstream"

        return
    }

    $behind = [int]$Matches[1]
    $ahead = [int]$Matches[2]

    if ($behind -eq 0 -and $ahead -eq 0) {
        Add-Result `
            -Status "PASS" `
            -Check "Git synchronization" `
            -Details "Local branch matches $upstream"
    }
    elseif ($behind -gt 0) {
        Add-Result `
            -Status "WARNING" `
            -Check "Git synchronization" `
            -Details "Local branch is $behind commit(s) behind and $ahead commit(s) ahead of $upstream"
    }
    else {
        Add-Result `
            -Status "WARNING" `
            -Check "Git synchronization" `
            -Details "Local branch is $ahead commit(s) ahead of $upstream"
    }
}

function Test-GitWorkingTree {
    $statusLines = @(& git status --porcelain)

    if ($statusLines.Count -eq 0) {
        Add-Result `
            -Status "PASS" `
            -Check "Git working tree" `
            -Details "Working tree is clean."
    }
    else {
        Add-Result `
            -Status "WARNING" `
            -Check "Git working tree" `
            -Details "$($statusLines.Count) uncommitted path(s) were found."

        Write-Host ""
        Write-Host "Uncommitted paths:" -ForegroundColor Cyan

        $statusLines | ForEach-Object {
            Write-Host "  $_"
        }
    }
}

function Test-ExpectedGitFiles {
    $expectedRelativePaths = @(
        "docs/career-development/README.md",
        "docs/career-development/knowledge/README.md",
        "docs/career-development/knowledge/career-development-log-knowledge-file-v2.2.md",
        "docs/career-development/behavior/README.md",
        "docs/career-development/career-development-gpt-v2.2-release-notes.md"
    )

    foreach ($relativePath in $expectedRelativePaths) {
        $tracked = (
            & git ls-files `
                --error-unmatch `
                -- `
                $relativePath `
                2>$null
        )

        if (
            $LASTEXITCODE -eq 0 -and
            -not [string]::IsNullOrWhiteSpace($tracked)
        ) {
            Add-Result `
                -Status "PASS" `
                -Check "Git tracks $relativePath" `
                -Details "The file is committed or staged in Git."
        }
        else {
            $fullPath = Join-Path $RepositoryRoot $relativePath

            if (Test-Path $fullPath) {
                Add-Result `
                    -Status "WARNING" `
                    -Check "Git tracks $relativePath" `
                    -Details "The file exists locally but is not currently tracked by Git."
            }
            else {
                Add-Result `
                    -Status "FAIL" `
                    -Check "Git tracks $relativePath" `
                    -Details "The required file does not exist."
            }
        }
    }
}

function Write-ReportFile {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss zzz"

    $lines = New-Object System.Collections.Generic.List[string]

    $lines.Add(
        "# Career Development GPT v2.2 Validation Report"
    )

    $lines.Add("")
    $lines.Add("- Generated: $timestamp")
    $lines.Add("- Repository: $RepositoryRoot")
    $lines.Add("- Passed: $script:PassCount")
    $lines.Add("- Warnings: $script:WarningCount")
    $lines.Add("- Failed: $script:FailCount")
    $lines.Add("")
    $lines.Add("| Status | Check | Details |")
    $lines.Add("|---|---|---|")

    foreach ($result in $script:Results) {
        $safeCheck = $result.Check.Replace("|", "\|")
        $safeDetails = $result.Details.Replace("|", "\|")

        $lines.Add(
            "| $($result.Status) | $safeCheck | $safeDetails |"
        )
    }

    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)

    [System.IO.File]::WriteAllText(
        $Path,
        ($lines -join "`r`n"),
        $utf8NoBom
    )
}

# -------------------------------------------------------------------
# Start validation
# -------------------------------------------------------------------

Write-Host ""
Write-Host `
    "Career Development GPT v2.2 Validation" `
    -ForegroundColor Cyan

Write-Host "Repository: $RepositoryRoot"
Write-Host ""

$gitValid = Test-GitRepository

if (-not $gitValid) {
    Write-Host ""

    Write-Host `
        "Validation stopped because this is not the repository root." `
        -ForegroundColor Red

    exit 1
}

# Required directories

Test-RequiredPath `
    -Name "Career Development directory" `
    -Path $CareerRoot `
    -Type "Directory" |
Out-Null

Test-RequiredPath `
    -Name "Knowledge directory" `
    -Path $Paths.KnowledgeFolder `
    -Type "Directory" |
Out-Null

Test-RequiredPath `
    -Name "Behavior directory" `
    -Path $Paths.BehaviorFolder `
    -Type "Directory" |
Out-Null

Test-RequiredPath `
    -Name "Training directory" `
    -Path $Paths.TrainingFolder `
    -Type "Directory" |
Out-Null

Test-RequiredPath `
    -Name "Applied Learning directory" `
    -Path $Paths.AppliedLearningFolder `
    -Type "Directory" |
Out-Null

Test-RequiredPath `
    -Name "Certifications directory" `
    -Path $Paths.CertificationsFolder `
    -Type "Directory" |
Out-Null

Test-RequiredPath `
    -Name "Source Notes directory" `
    -Path $Paths.SourceNotesFolder `
    -Type "Directory" |
Out-Null

# Required files

Test-RequiredPath `
    -Name "Career Development README" `
    -Path $Paths.CareerReadme `
    -Type "File" |
Out-Null

Test-RequiredPath `
    -Name "Knowledge README" `
    -Path $Paths.KnowledgeReadme `
    -Type "File" |
Out-Null

Test-RequiredPath `
    -Name "Knowledge file v2.2" `
    -Path $Paths.KnowledgeFile `
    -Type "File" |
Out-Null

Test-RequiredPath `
    -Name "Behavior README" `
    -Path $Paths.BehaviorReadme `
    -Type "File" |
Out-Null

Test-RequiredPath `
    -Name "Career Development Log index" `
    -Path $Paths.CareerLog `
    -Type "File" |
Out-Null

Test-RequiredPath `
    -Name "Skills index" `
    -Path $Paths.SkillsIndex `
    -Type "File" |
Out-Null

Test-RequiredPath `
    -Name "Goals and Development Plan" `
    -Path $Paths.GoalsPlan `
    -Type "File" |
Out-Null

Test-RequiredPath `
    -Name "v2.2 release notes" `
    -Path $Paths.ReleaseNotes `
    -Type "File" |
Out-Null

# README content

Test-TextContains `
    -CheckName "Career Development README navigation" `
    -Path $Paths.CareerReadme `
    -RequiredStrings @(
        "<!-- CAREER-DEVELOPMENT-NAVIGATION:START -->",
        "<!-- CAREER-DEVELOPMENT-NAVIGATION:END -->",
        "knowledge/",
        "behavior/",
        "training/",
        "applied-learning/",
        "certifications/",
        "source-notes/"
    )

Test-TextContains `
    -CheckName "Knowledge README purpose and routing" `
    -Path $Paths.KnowledgeReadme `
    -RequiredStrings @(
        "# Career Development Knowledge",
        "## Purpose",
        "../behavior/",
        "../training/",
        "../applied-learning/",
        "../certifications/",
        "../source-notes/",
        "career-development-log-knowledge-file-v2.2.md"
    )

Test-TextContains `
    -CheckName "Behavior README purpose and routing" `
    -Path $Paths.BehaviorReadme `
    -RequiredStrings @(
        "# Career Development Behavior",
        "## Purpose",
        "../knowledge/",
        "../training/",
        "../applied-learning/",
        "../certifications/",
        "../source-notes/"
    )

# Knowledge-file routing rules

Test-TextContains `
    -CheckName "Knowledge file artifact-routing section" `
    -Path $Paths.KnowledgeFile `
    -RequiredStrings @(
        "<!-- ARTIFACT-ROUTING:START -->",
        "<!-- ARTIFACT-ROUTING:END -->",
        "docs/career-development/knowledge/",
        "docs/career-development/behavior/",
        "docs/career-development/training/",
        "docs/career-development/certifications/",
        "docs/career-development/applied-learning/",
        "docs/career-development/source-notes/",
        "do not create a new top-level folder without explicit approval"
    )

# Core YAML validation

Test-YamlFields `
    -Name "Knowledge file" `
    -Path $Paths.KnowledgeFile `
    -RequiredFields @(
        "title",
        "id",
        "object_type",
        "status"
    )

Test-YamlFields `
    -Name "Release notes" `
    -Path $Paths.ReleaseNotes `
    -RequiredFields @(
        "title",
        "id",
        "object_type",
        "status"
    )

Test-ReleaseState -Path $Paths.ReleaseNotes

# Backup-file validation

Test-BackupFiles -Root $CareerRoot

# Git validation

Test-GitBranch
Test-GitRemote
Test-GitSync
Test-GitWorkingTree
Test-ExpectedGitFiles

# -------------------------------------------------------------------
# Summary
# -------------------------------------------------------------------

$reportPath = Join-Path `
    $RepositoryRoot `
    "career-development-v2.2-validation-report.md"

Write-ReportFile -Path $reportPath

Write-Host ""
Write-Host "------------------------------------------------------------"
Write-Host "Validation Summary" -ForegroundColor Cyan
Write-Host "------------------------------------------------------------"
Write-Host "Passed:   $script:PassCount" -ForegroundColor Green
Write-Host "Warnings: $script:WarningCount" -ForegroundColor Yellow
Write-Host "Failed:   $script:FailCount" -ForegroundColor Red
Write-Host ""
Write-Host "Report created at:"
Write-Host "  $reportPath"
Write-Host ""

if ($script:FailCount -gt 0) {
    Write-Host "RESULT: VALIDATION FAILED" -ForegroundColor Red
    Write-Host "Resolve the blocking failures before committing."
    exit 1
}

if ($script:WarningCount -gt 0) {
    Write-Host `
        "RESULT: STRUCTURE PASSED WITH WARNINGS" `
        -ForegroundColor Yellow

    Write-Host (
        "Review the warnings. Based on the current plan, Project 1 " +
        "is not complete while the raw-source acceptance test remains pending."
    )

    exit 0
}

Write-Host "RESULT: ALL VALIDATIONS PASSED" -ForegroundColor Green
exit 0
