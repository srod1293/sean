[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"

$repositoryRoot = (Get-Location).Path

$outputDirectory = Join-Path `
    $repositoryRoot `
    "reports\architecture-review"

$inventoryPath = Join-Path `
    $outputDirectory `
    "metadata-adoption-inventory.csv"

$summaryPath = Join-Path `
    $outputDirectory `
    "metadata-adoption-summary.md"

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

    $rootPath = [System.IO.Path]::GetFullPath(
        $repositoryRoot
    )

    $targetPath = [System.IO.Path]::GetFullPath(
        $Path
    )

    if (
        -not $rootPath.EndsWith(
            [System.IO.Path]::DirectorySeparatorChar
        )
    ) {
        $rootPath += [System.IO.Path]::DirectorySeparatorChar
    }

    $rootUri = New-Object System.Uri($rootPath)
    $targetUri = New-Object System.Uri($targetPath)

    $relativeUri = $rootUri.MakeRelativeUri($targetUri)

    return [System.Uri]::UnescapeDataString(
        $relativeUri.ToString()
    ).Replace("/", "\")
}

function Get-FrontMatter {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyCollection()]
        [AllowEmptyString()]
        [string[]]$Lines
    )

    if ($Lines.Count -lt 3) {
        return [PSCustomObject]@{
            HasFrontMatter = $false
            IsClosed       = $false
            Lines          = @()
        }
    }

    if ($Lines[0].Trim() -ne "---") {
        return [PSCustomObject]@{
            HasFrontMatter = $false
            IsClosed       = $false
            Lines          = @()
        }
    }

    $closingDelimiterIndex = -1

    for (
        $index = 1
        $index -lt $Lines.Count
        $index++
    ) {
        if ($Lines[$index].Trim() -eq "---") {
            $closingDelimiterIndex = $index
            break
        }
    }

    if ($closingDelimiterIndex -lt 1) {
        return [PSCustomObject]@{
            HasFrontMatter = $true
            IsClosed       = $false
            Lines          = @()
        }
    }

    $frontMatterLines = @()

    if ($closingDelimiterIndex -gt 1) {
        $frontMatterLines = @(
            $Lines[1..($closingDelimiterIndex - 1)]
        )
    }

    return [PSCustomObject]@{
        HasFrontMatter = $true
        IsClosed       = $true
        Lines          = $frontMatterLines
    }
}

function Get-FrontMatterValue {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyCollection()]
        [AllowEmptyString()]
        [string[]]$Lines,

        [Parameter(Mandatory = $true)]
        [string]$Field
    )

    $pattern = (
        "^\s*" +
        [regex]::Escape($Field) +
        ":\s*(.*)$"
    )

    foreach ($line in $Lines) {
        if ($line -match $pattern) {
            return $Matches[1].Trim().Trim('"').Trim("'")
        }
    }

    return ""
}

function Test-HasValue {
    param(
        [AllowNull()]
        [string]$Value
    )

    return -not [string]::IsNullOrWhiteSpace($Value)
}

function Get-Classification {
    param(
        [Parameter(Mandatory = $true)]
        [string]$RelativePath,

        [Parameter(Mandatory = $true)]
        [string]$FileName,

        [Parameter(Mandatory = $true)]
        [bool]$HasFrontMatter,

        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$Id,

        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$ObjectType
    )

    if ($RelativePath -like "reports\*") {
        return "supporting-generated"
    }

    if ($RelativePath -like "docs\architecture\*.md") {
        return "managed-required"
    }

    if ($RelativePath -like "templates\*") {
        return "managed-candidate"
    }

    if ($FileName -eq "README.md") {
        return "navigation-review"
    }

    if (
        $HasFrontMatter -or
        (Test-HasValue -Value $Id) -or
        (Test-HasValue -Value $ObjectType)
    ) {
        return "managed-existing"
    }

    return "unclassified"
}

Write-Host ""
Write-Host "=== Metadata Adoption Inventory ==="
Write-Host "Repository root: $repositoryRoot"
Write-Host ""

$markdownFiles = @(
    Get-ChildItem `
        -LiteralPath $repositoryRoot `
        -Filter "*.md" `
        -File `
        -Recurse |
    Where-Object {
        $relativePath = Get-RepositoryRelativePath `
            -Path $_.FullName

        $relativePath -notlike `
            "reports\architecture-review\backups\*"
    }
)

$inventory = @(
    foreach ($file in $markdownFiles) {
        $lines = [System.IO.File]::ReadAllLines(
            $file.FullName
        )

        $frontMatter = Get-FrontMatter `
            -Lines $lines

        $frontMatterLines = @(
            $frontMatter.Lines
        )

        $id = ""
        $objectType = ""
        $title = ""
        $status = ""
        $owner = ""
        $version = ""
        $canonicalPath = ""

        if (
            $frontMatter.HasFrontMatter -and
            $frontMatter.IsClosed
        ) {
            $id = Get-FrontMatterValue `
                -Lines $frontMatterLines `
                -Field "id"

            $objectType = Get-FrontMatterValue `
                -Lines $frontMatterLines `
                -Field "object_type"

            $title = Get-FrontMatterValue `
                -Lines $frontMatterLines `
                -Field "title"

            $status = Get-FrontMatterValue `
                -Lines $frontMatterLines `
                -Field "status"

            $owner = Get-FrontMatterValue `
                -Lines $frontMatterLines `
                -Field "owner"

            $version = Get-FrontMatterValue `
                -Lines $frontMatterLines `
                -Field "version"

            $canonicalPath = Get-FrontMatterValue `
                -Lines $frontMatterLines `
                -Field "canonical_path"
        }

        $relativePath = Get-RepositoryRelativePath `
            -Path $file.FullName

        $requiredFieldsComplete = (
            (Test-HasValue -Value $id) -and
            (Test-HasValue -Value $objectType) -and
            (Test-HasValue -Value $title) -and
            (Test-HasValue -Value $status)
        )

        $architectureFieldsComplete = (
            $requiredFieldsComplete -and
            (Test-HasValue -Value $owner) -and
            (Test-HasValue -Value $version) -and
            (Test-HasValue -Value $canonicalPath)
        )

        $classification = Get-Classification `
            -RelativePath $relativePath `
            -FileName $file.Name `
            -HasFrontMatter $frontMatter.HasFrontMatter `
            -Id $id `
            -ObjectType $objectType

        [PSCustomObject]@{
            File                       = $relativePath
            HasFrontMatter             = $frontMatter.HasFrontMatter
            FrontMatterClosed          = $frontMatter.IsClosed
            Id                         = $id
            ObjectType                 = $objectType
            Title                      = $title
            Status                     = $status
            Owner                      = $owner
            Version                    = $version
            CanonicalPath              = $canonicalPath
            RequiredFieldsComplete     = $requiredFieldsComplete
            ArchitectureFieldsComplete = $architectureFieldsComplete
            Classification             = $classification
        }
    }
)

$inventory |
    Sort-Object File |
    Export-Csv `
        -Path $inventoryPath `
        -NoTypeInformation `
        -Encoding UTF8

$totalFiles = @($inventory).Count

$withFrontMatter = @(
    $inventory |
    Where-Object {
        $_.HasFrontMatter -eq $true
    }
).Count

$withoutFrontMatter = (
    $totalFiles -
    $withFrontMatter
)

$unclosedFrontMatter = @(
    $inventory |
    Where-Object {
        $_.HasFrontMatter -eq $true -and
        $_.FrontMatterClosed -eq $false
    }
).Count

$completeRequiredMetadata = @(
    $inventory |
    Where-Object {
        $_.RequiredFieldsComplete -eq $true
    }
).Count

$incompleteExistingMetadata = @(
    $inventory |
    Where-Object {
        $_.HasFrontMatter -eq $true -and
        $_.RequiredFieldsComplete -eq $false
    }
).Count

$architectureDocuments = @(
    $inventory |
    Where-Object {
        $_.Classification -eq "managed-required"
    }
)

$architectureDocumentsComplete = @(
    $architectureDocuments |
    Where-Object {
        $_.ArchitectureFieldsComplete -eq $true
    }
).Count

$classificationCounts = @(
    $inventory |
    Group-Object Classification |
    Sort-Object Name
)

$summaryLines = @()

$summaryLines += "# Metadata Adoption Summary"
$summaryLines += ""
$summaryLines += "- Markdown files reviewed: $totalFiles"
$summaryLines += "- Files with YAML frontmatter: $withFrontMatter"
$summaryLines += "- Files without YAML frontmatter: $withoutFrontMatter"
$summaryLines += "- Files with unclosed YAML frontmatter: $unclosedFrontMatter"
$summaryLines += (
    "- Files with all four required metadata fields: " +
    $completeRequiredMetadata
)
$summaryLines += (
    "- Files with frontmatter but incomplete required metadata: " +
    $incompleteExistingMetadata
)
$summaryLines += (
    "- Architecture documents with complete architecture metadata: " +
    "$architectureDocumentsComplete of $(@($architectureDocuments).Count)"
)
$summaryLines += ""
$summaryLines += "## Classification"
$summaryLines += ""
$summaryLines += "| Classification | Files |"
$summaryLines += "|---|---:|"

foreach ($group in $classificationCounts) {
    $summaryLines += (
        "| " +
        $group.Name +
        " | " +
        $group.Count +
        " |"
    )
}

$summaryLines += ""
$summaryLines += "## Classification Meaning"
$summaryLines += ""
$summaryLines += '- `managed-required`: Architecture Handbook documents that must comply with the architecture metadata requirements.'
$summaryLines += '- `managed-existing`: Files already using frontmatter or managed-object fields.'
$summaryLines += '- `managed-candidate`: Templates or other high-value files that may benefit from managed metadata.'
$summaryLines += '- `navigation-review`: README files requiring a separate navigation-value assessment.'
$summaryLines += '- `supporting-generated`: Generated reports that are normally exempt from managed metadata.'
$summaryLines += '- `unclassified`: Files requiring content-family review before a metadata decision is made.'
$summaryLines += ""
$summaryLines += "## Generated Report"
$summaryLines += ""
$summaryLines += '- `metadata-adoption-inventory.csv`'

[System.IO.File]::WriteAllLines(
    $summaryPath,
    $summaryLines,
    (New-Object System.Text.UTF8Encoding($false))
)

Write-Host "Markdown files reviewed: $totalFiles"
Write-Host "With YAML frontmatter: $withFrontMatter"
Write-Host "Without YAML frontmatter: $withoutFrontMatter"
Write-Host "Unclosed YAML frontmatter: $unclosedFrontMatter"
Write-Host (
    "With all required metadata fields: " +
    $completeRequiredMetadata
)
Write-Host (
    "With frontmatter but incomplete required metadata: " +
    $incompleteExistingMetadata
)
Write-Host (
    "Architecture metadata complete: " +
    "$architectureDocumentsComplete of " +
    "$(@($architectureDocuments).Count)"
)
Write-Host ""
Write-Host "Classifications:"

$classificationCounts |
    Select-Object Name, Count |
    Format-Table -AutoSize

Write-Host "Reports generated:"
Write-Host (
    "  reports\architecture-review\" +
    "metadata-adoption-inventory.csv"
)
Write-Host (
    "  reports\architecture-review\" +
    "metadata-adoption-summary.md"
)