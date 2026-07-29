[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"

$repositoryRoot = (Get-Location).Path
$outputDirectory = Join-Path `
    $repositoryRoot `
    "reports\architecture-review"

$inventoryPath = Join-Path `
    $outputDirectory `
    "relative-link-inventory.csv"

$brokenLinksPath = Join-Path `
    $outputDirectory `
    "broken-relative-links.csv"

$summaryPath = Join-Path `
    $outputDirectory `
    "relative-link-summary.md"

if (-not (Test-Path -LiteralPath $outputDirectory)) {
    New-Item `
        -ItemType Directory `
        -Path $outputDirectory `
        -Force |
    Out-Null
}

function Get-RepositoryRelativePath {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $fullPath = [System.IO.Path]::GetFullPath($Path)
    $rootPath = [System.IO.Path]::GetFullPath($repositoryRoot)

    if (-not $rootPath.EndsWith("\")) {
        $rootPath += "\"
    }

    $rootUri = New-Object System.Uri($rootPath)
    $pathUri = New-Object System.Uri($fullPath)

    return [System.Uri]::UnescapeDataString(
        $rootUri.MakeRelativeUri($pathUri).ToString()
    ).Replace("/", "\")
}

function Remove-LinkFragmentAndQuery {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Destination
    )

    $cleanDestination = $Destination

    $fragmentIndex = $cleanDestination.IndexOf("#")
    if ($fragmentIndex -ge 0) {
        $cleanDestination = $cleanDestination.Substring(
            0,
            $fragmentIndex
        )
    }

    $queryIndex = $cleanDestination.IndexOf("?")
    if ($queryIndex -ge 0) {
        $cleanDestination = $cleanDestination.Substring(
            0,
            $queryIndex
        )
    }

    return $cleanDestination
}

function Test-IsExternalOrIgnoredLink {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Destination
    )

    if ([string]::IsNullOrWhiteSpace($Destination)) {
        return $true
    }

    if ($Destination.StartsWith("#")) {
        return $true
    }

    if ($Destination -match "^[a-zA-Z][a-zA-Z0-9+.-]*:") {
        return $true
    }

    if ($Destination.StartsWith("//")) {
        return $true
    }

    if ($Destination.StartsWith("mailto:")) {
        return $true
    }

    return $false
}

function Resolve-LinkTarget {
    param(
        [Parameter(Mandatory = $true)]
        [string]$SourceFile,

        [Parameter(Mandatory = $true)]
        [string]$Destination
    )

    $cleanDestination = Remove-LinkFragmentAndQuery `
        -Destination $Destination

    $decodedDestination = [System.Uri]::UnescapeDataString(
        $cleanDestination
    )

    $normalizedDestination = $decodedDestination.Replace(
        "/",
        "\"
    )

    $sourceDirectory = Split-Path `
        -Parent `
        $SourceFile

    return [System.IO.Path]::GetFullPath(
        (Join-Path $sourceDirectory $normalizedDestination)
    )
}

Write-Host ""
Write-Host "=== Relative-Link Validation ==="
Write-Host "Repository root: $repositoryRoot"
Write-Host ""

$markdownFiles = @(
    Get-ChildItem `
        -Path $repositoryRoot `
        -Recurse `
        -File `
        -Filter "*.md" |
    Where-Object {
        $_.FullName -notmatch "\\\.git\\" -and
        $_.FullName -notmatch "\\node_modules\\" -and

        # Generated review reports contain embedded README proposals whose
        # relative links are intended for other destination directories.
        $_.FullName -notmatch "\\reports\\readme-strategy\\" -and

        # Workflow documents contain contextual/example links rather than
        # live repository navigation.
        $_.Name -ne "phase-2-repository-readmes.md" -and

        # This template intentionally uses placeholder destinations.
        $_.FullName -notmatch `
            "\\templates\\repository-readme-template\.md$"
    }
)

$linkResults = New-Object System.Collections.Generic.List[object]

foreach ($markdownFile in $markdownFiles) {
    $lines = [System.IO.File]::ReadAllLines(
        $markdownFile.FullName
    )

    for ($lineIndex = 0; $lineIndex -lt $lines.Count; $lineIndex++) {
        $line = $lines[$lineIndex]

        $matches = [regex]::Matches(
            $line,
            '(?<!!)\[[^\]]*\]\((?<destination>[^)\s]+)(?:\s+"[^"]*")?\)'
        )

        foreach ($match in $matches) {
            $destination = $match.Groups[
                "destination"
            ].Value.Trim()

            if (
                Test-IsExternalOrIgnoredLink `
                    -Destination $destination
            ) {
                continue
            }

            try {
                $resolvedPath = Resolve-LinkTarget `
                    -SourceFile $markdownFile.FullName `
                    -Destination $destination

                $exists = Test-Path -LiteralPath $resolvedPath
                $resolutionError = ""
            }
            catch {
                $resolvedPath = ""
                $exists = $false
                $resolutionError = $_.Exception.Message
            }

            $linkResults.Add(
                [PSCustomObject]@{
                    SourceFile = Get-RepositoryRelativePath `
                        -Path $markdownFile.FullName
                    LineNumber = $lineIndex + 1
                    Destination = $destination
                    ResolvedPath = if ($resolvedPath) {
                        Get-RepositoryRelativePath `
                            -Path $resolvedPath
                    }
                    else {
                        ""
                    }
                    Exists = $exists
                    ResolutionError = $resolutionError
                    SourceLine = $line.Trim()
                }
            )
        }
    }
}

$brokenLinks = @(
    $linkResults |
    Where-Object {
        -not $_.Exists
    }
)

$linkResults |
    Export-Csv `
        -Path $inventoryPath `
        -NoTypeInformation `
        -Encoding UTF8

$brokenLinks |
    Export-Csv `
        -Path $brokenLinksPath `
        -NoTypeInformation `
        -Encoding UTF8

$totalLinks = $linkResults.Count
$validLinks = (
    $linkResults |
    Where-Object Exists
).Count

$brokenLinkCount = $brokenLinks.Count

$summary = @"
# Relative-Link Validation Summary

- Markdown files reviewed: $($markdownFiles.Count)
- Relative links reviewed: $totalLinks
- Valid relative links: $validLinks
- Broken relative links: $brokenLinkCount

## Generated Reports

- `relative-link-inventory.csv`
- `broken-relative-links.csv`
"@

[System.IO.File]::WriteAllText(
    $summaryPath,
    $summary,
    (New-Object System.Text.UTF8Encoding($false))
)

Write-Host "Markdown files reviewed: $($markdownFiles.Count)"
Write-Host "Relative links reviewed: $totalLinks"
Write-Host "Valid relative links: $validLinks"
Write-Host "Broken relative links: $brokenLinkCount"
Write-Host ""
Write-Host "Reports generated:"
Write-Host "  reports\architecture-review\relative-link-inventory.csv"
Write-Host "  reports\architecture-review\broken-relative-links.csv"
Write-Host "  reports\architecture-review\relative-link-summary.md"