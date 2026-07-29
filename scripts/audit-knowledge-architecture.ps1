[CmdletBinding()]
param(
    [string]$RootPath = (Resolve-Path ".").Path,
    [string]$OutputPath = "reports\architecture-review"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Write-Section {
    param(
        [Parameter(Mandatory)]
        [string]$Title
    )

    Write-Host ""
    Write-Host "=== $Title ==="
}

function Get-RepositoryRelativePath {
    param(
        [Parameter(Mandatory)]
        [string]$BasePath,

        [Parameter(Mandatory)]
        [string]$FullPath
    )

    $normalizedBasePath = [System.IO.Path]::GetFullPath($BasePath).TrimEnd(
        [char[]]@("\", "/")
    )

    $normalizedFullPath = [System.IO.Path]::GetFullPath($FullPath)

    if (-not $normalizedFullPath.StartsWith(
        $normalizedBasePath,
        [System.StringComparison]::OrdinalIgnoreCase
    )) {
        throw "Path '$FullPath' is not inside repository root '$BasePath'."
    }

    return $normalizedFullPath.Substring(
        $normalizedBasePath.Length
    ).TrimStart(
        [char[]]@("\", "/")
    )
}

Write-Section "Knowledge Architecture Audit"

$resolvedRootPath = (Resolve-Path $RootPath).Path
$resolvedOutputPath = Join-Path $resolvedRootPath $OutputPath

Write-Host "Repository root: $resolvedRootPath"
Write-Host "Output path:     $resolvedOutputPath"

if (-not (Test-Path $resolvedOutputPath)) {
    New-Item `
        -ItemType Directory `
        -Path $resolvedOutputPath `
        -Force | Out-Null
}

Write-Section "Repository Inventory"

$excludedDirectories = @(
    ".git",
    ".venv",
    "node_modules"
)

$markdownFiles = @(
    Get-ChildItem `
        -Path $resolvedRootPath `
        -Filter "*.md" `
        -File `
        -Recurse |
        Where-Object {
            $relativePath = Get-RepositoryRelativePath `
                -BasePath $resolvedRootPath `
                -FullPath $_.FullName

            -not ($excludedDirectories | Where-Object {
                $relativePath -eq $_ -or
                $relativePath -like "$_\*"
            })
        } |
        ForEach-Object {
            $relativePath = Get-RepositoryRelativePath `
                -BasePath $resolvedRootPath `
                -FullPath $_.FullName

            $directory = [System.IO.Path]::GetDirectoryName(
                $relativePath
            )

            $firstHeading = Get-Content $_.FullName |
                Where-Object { $_ -match '^#\s+' } |
                Select-Object -First 1

            [PSCustomObject]@{
                Path = $relativePath.Replace("\", "/")
                FileName = $_.Name
                Directory = if (
                    [string]::IsNullOrWhiteSpace($directory)
                ) {
                    "."
                }
                else {
                    $directory.Replace("\", "/")
                }
                Title = if ($firstHeading) {
                    $firstHeading -replace '^#\s+', ''
                }
                else {
                    ""
                }
                SizeBytes = $_.Length
                LastModified = $_.LastWriteTime.ToString(
                    "yyyy-MM-dd HH:mm:ss"
                )
            }
        } |
        Sort-Object Path
)

$inventoryPath = Join-Path `
    $resolvedOutputPath `
    "repository-inventory.csv"

$markdownFiles |
    Export-Csv `
        -Path $inventoryPath `
        -NoTypeInformation `
        -Encoding utf8

$summaryPath = Join-Path `
    $resolvedOutputPath `
    "audit-summary.md"

$summary = @"
# Knowledge Architecture Audit Summary

## Repository Inventory

- Markdown files: $($markdownFiles.Count)
- Audit date: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")
- Repository root: ``$resolvedRootPath``

## Generated Artifacts

- ``repository-inventory.csv``

## Current Scope

This audit currently inventories Markdown documents only. No repository content was modified.
"@

Set-Content `
    -Path $summaryPath `
    -Value $summary `
    -Encoding utf8

Write-Host "Markdown files found: $($markdownFiles.Count)"
Write-Host "Inventory created:    $inventoryPath"
Write-Host "Summary created:      $summaryPath"

Write-Host ""
Write-Host "Audit completed successfully."
Write-Host "No repository content files were changed."