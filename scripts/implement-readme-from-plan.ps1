[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [string]$Target,

    [string]$PlanPath = ".\docs\architecture\phase-2-repository-readmes.md",

    [switch]$Apply
)

$ErrorActionPreference = "Stop"

function Normalize-Text {
    param([string]$Text)

    if ($null -eq $Text) {
        return ""
    }

    return ($Text -replace "`r`n", "`n" -replace "`r", "`n").Trim()
}

if (-not (Test-Path -LiteralPath $PlanPath)) {
    Write-Error "Implementation plan not found: $PlanPath"
    throw "The README implementation script stopped because validation failed."
}

$planContent = Get-Content -LiteralPath $PlanPath -Raw

$sourcePattern = '(?m)^# Source File:\s*(.+?)\s*$'
$sourceMatches = [regex]::Matches($planContent, $sourcePattern)

if ($sourceMatches.Count -eq 0) {
    Write-Error "No '# Source File:' sections were found in $PlanPath."
    throw "The README implementation script stopped because validation failed."
}

$availableTargets = foreach ($match in $sourceMatches) {
    $match.Groups[1].Value.Trim()
}

if ([string]::IsNullOrWhiteSpace($Target)) {
    Write-Host ""
    Write-Host "Approved README implementation targets:"
    Write-Host ""

    for ($i = 0; $i -lt $availableTargets.Count; $i++) {
        Write-Host ("{0}. {1}" -f ($i + 1), $availableTargets[$i])
    }

    Write-Host ""
    Write-Host "Example:"
    Write-Host '.\scripts\implement-readme-from-plan.ps1 -Target "templates/README.md"'
    return
}

$normalizedTarget = $Target.Replace("\", "/").Trim()

$matchedTarget = $availableTargets |
    Where-Object {
        $_.Replace("\", "/").Trim() -eq $normalizedTarget
    } |
    Select-Object -First 1

if (-not $matchedTarget) {
    Write-Error "Target '$Target' is not an approved source file in the implementation plan."
    Write-Host ""
    Write-Host "Approved targets:"

    $availableTargets | ForEach-Object {
        Write-Host " - $_"
    }

    throw "The README implementation script stopped because validation failed."
}

$escapedTarget = [regex]::Escape($matchedTarget)

$sectionPattern = "(?ms)^# Source File:\s*$escapedTarget\s*\r?\n(.*?)(?=^# Source File:|\z)"
$sectionMatch = [regex]::Match($planContent, $sectionPattern)

if (-not $sectionMatch.Success) {
    Write-Error "The approved content section could not be extracted for: $matchedTarget"
    throw "The README implementation script stopped because validation failed."
}

$approvedContent = Normalize-Text $sectionMatch.Groups[1].Value
$targetPath = ".\" + $matchedTarget.Replace("/", "\")

$temporaryDirectory = Join-Path $env:TEMP "repository-readme-implementation"
$temporaryPath = Join-Path `
    $temporaryDirectory `
    (($matchedTarget -replace '[\\/:*?"<>|]', "_") + ".approved.md")

New-Item `
    -ItemType Directory `
    -Path $temporaryDirectory `
    -Force |
    Out-Null

Set-Content `
    -LiteralPath $temporaryPath `
    -Value ($approvedContent + [Environment]::NewLine) `
    -Encoding utf8

Write-Host ""
Write-Host "Implementation target: $matchedTarget"
Write-Host "Plan: $PlanPath"
Write-Host "Live path: $targetPath"
Write-Host ""

if (Test-Path -LiteralPath $targetPath) {
    $currentContent = Normalize-Text (
        Get-Content -LiteralPath $targetPath -Raw
    )

    if ($currentContent -eq $approvedContent) {
        Write-Host "MATCH: The live README already matches the approved content."
    }
    else {
        Write-Host "DIFFERENCES FOUND"
        Write-Host ""

        git diff --no-index -- "$targetPath" "$temporaryPath"

        if ($LASTEXITCODE -notin @(0, 1)) {
            Write-Error "Git comparison failed with exit code $LASTEXITCODE."
            throw "Git comparison failed with exit code $LASTEXITCODE."
        }
    }

    Write-Host ""
    Write-Host "Possible encoding-corruption lines:"

    $encodingFindings = Get-Content -LiteralPath $targetPath |
        Select-String -Pattern '[\u00C2\u00C3\u00E2]'

    if ($encodingFindings) {
        $encodingFindings |
            ForEach-Object {
                Write-Host ("Line {0}: {1}" -f $_.LineNumber, $_.Line.Trim())
            }
    }
    else {
        Write-Host "None detected."
    }
}
else {
    Write-Host "TARGET DOES NOT EXIST"
    Write-Host "The approved content will create it when -Apply is used."
}

if (-not $Apply) {
    Write-Host ""
    Write-Host "Review only. No repository file was changed."
    Write-Host ""
    Write-Host "To apply the approved content, run:"
    Write-Host ".\scripts\implement-readme-from-plan.ps1 -Target `"$matchedTarget`" -Apply"
    return
}

$parentDirectory = Split-Path -Parent $targetPath

if (
    -not [string]::IsNullOrWhiteSpace($parentDirectory) -and
    -not (Test-Path -LiteralPath $parentDirectory)
) {
    New-Item `
        -ItemType Directory `
        -Path $parentDirectory `
        -Force |
        Out-Null
}

Set-Content `
    -LiteralPath $targetPath `
    -Value ($approvedContent + [Environment]::NewLine) `
    -Encoding utf8

Write-Host ""
Write-Host "APPLIED: Approved content written to $targetPath"
Write-Host ""
Write-Host "Repository diff:"
Write-Host ""

git diff -- "$targetPath"

Write-Host ""
Write-Host "Next validation commands:"
Write-Host "git status --short"
Write-Host "git diff --check"
Write-Host "git diff -- `"$targetPath`""