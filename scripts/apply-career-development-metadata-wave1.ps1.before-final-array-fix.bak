[CmdletBinding()]
param(
    [switch]$Apply
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = "Stop"

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

$scriptDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
$repositoryRoot = Split-Path -Parent $scriptDirectory

$trainingDirectory = Join-Path `
    $repositoryRoot `
    "docs\career-development\training"

$sourceNotesDirectory = Join-Path `
    $repositoryRoot `
    "docs\career-development\source-notes"

$inventoryPath = Join-Path `
    $repositoryRoot `
    "reports\architecture-review\metadata-adoption-inventory.csv"

$reportDirectory = Join-Path `
    $repositoryRoot `
    "reports\architecture-review"

$reportPath = Join-Path `
    $reportDirectory `
    "career-development-metadata-wave1-assignments.csv"

$expectedTrainingCount = 94
$expectedSourceNoteCount = 4

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

function Get-RepositoryRelativePath {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    $rootPath = [System.IO.Path]::GetFullPath($repositoryRoot)
    $targetPath = [System.IO.Path]::GetFullPath($Path)

    if (-not $rootPath.EndsWith(
        [System.IO.Path]::DirectorySeparatorChar.ToString()
    )) {
        $rootPath += [System.IO.Path]::DirectorySeparatorChar
    }

    $rootUri = New-Object System.Uri($rootPath)
    $targetUri = New-Object System.Uri($targetPath)

    $relativeUri = $rootUri.MakeRelativeUri($targetUri)

    return [System.Uri]::UnescapeDataString(
        $relativeUri.ToString()
    ).Replace(
        "/",
        [System.IO.Path]::DirectorySeparatorChar
    )
}

function Get-PreferredNewLine {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$Text
    )

    if ($Text.Contains("`r`n")) {
        return "`r`n"
    }

    return "`n"
}

function Get-FrontMatter {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$Text
    )

    $pattern = '\A---\r?\n(?<yaml>.*?)(?:\r?\n)---(?<body>(?:\r?\n.*)?)\z'

    $match = [System.Text.RegularExpressions.Regex]::Match(
        $Text,
        $pattern,
        [System.Text.RegularExpressions.RegexOptions]::Singleline
    )

    if (-not $match.Success) {
        return $null
    }

    return [PSCustomObject]@{
        Yaml = $match.Groups["yaml"].Value
        Body = $match.Groups["body"].Value
    }
}

function Get-YamlScalarValue {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$Yaml,

        [Parameter(Mandatory = $true)]
        [string]$FieldName
    )

    $escapedFieldName = [Regex]::Escape($FieldName)
    $pattern = "(?m)^\s*$escapedFieldName\s*:\s*(?<value>.*?)\s*$"

    $match = [Regex]::Match($Yaml, $pattern)

    if (-not $match.Success) {
        return ""
    }

    $value = $match.Groups["value"].Value.Trim()

    if (
        ($value.StartsWith('"') -and $value.EndsWith('"')) -or
        ($value.StartsWith("'") -and $value.EndsWith("'"))
    ) {
        if ($value.Length -ge 2) {
            $value = $value.Substring(1, $value.Length - 2)
        }
    }

    return $value.Trim()
}

function Test-YamlFieldExists {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$Yaml,

        [Parameter(Mandatory = $true)]
        [string]$FieldName
    )

    $escapedFieldName = [Regex]::Escape($FieldName)
    $pattern = "(?m)^\s*$escapedFieldName\s*:"

    return [Regex]::IsMatch($Yaml, $pattern)
}

function Add-MetadataFields {
    param(
        [Parameter(Mandatory = $true)]
        [AllowEmptyString()]
        [string]$Yaml,

        [Parameter(Mandatory = $true)]
        [string]$Id,

        [Parameter(Mandatory = $true)]
        [string]$ObjectType,

        [Parameter(Mandatory = $true)]
        [string]$NewLine
    )

    $lines = @(
        $Yaml -split "\r?\n"
    )

    $titleIndex = -1

    for ($index = 0; $index -lt $lines.Count; $index++) {
        if ($lines[$index] -match '^\s*title\s*:') {
            $titleIndex = $index
            break
        }
    }

    $newMetadataLines = @(
        "id: $Id"
        "object_type: $ObjectType"
    )

    if ($titleIndex -ge 0) {
        $before = @($lines[0..$titleIndex])

        $after = @()

        if ($titleIndex + 1 -lt $lines.Count) {
            $after = @(
                $lines[($titleIndex + 1)..($lines.Count - 1)]
            )
        }

        $updatedLines = @(
            $before
            $newMetadataLines
            $after
        )
    }
    else {
        $updatedLines = @(
            $newMetadataLines
            $lines
        )
    }

    return ($updatedLines -join $NewLine)
}

function Get-MarkdownFiles {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Directory
    )

    if (-not (Test-Path -LiteralPath $Directory -PathType Container)) {
        throw "Required directory does not exist: $Directory"
    }

    return @(
        Get-ChildItem `
            -LiteralPath $Directory `
            -Filter "*.md" `
            -File `
            -Recurse |
        Sort-Object {
            Get-RepositoryRelativePath -Path $_.FullName
        }
    )
}

function Get-CurrentRepositoryIds {
    $records = New-Object System.Collections.Generic.List[object]

    $markdownFiles = @(
        Get-ChildItem `
            -LiteralPath $repositoryRoot `
            -Filter "*.md" `
            -File `
            -Recurse
    )

    foreach ($file in $markdownFiles) {
        $text = [System.IO.File]::ReadAllText($file.FullName)
        $frontMatter = Get-FrontMatter -Text $text

        if ($null -eq $frontMatter) {
            continue
        }

        $id = Get-YamlScalarValue `
            -Yaml $frontMatter.Yaml `
            -FieldName "id"

        if ([string]::IsNullOrWhiteSpace($id)) {
            continue
        }

        $records.Add(
            [PSCustomObject]@{
                File = Get-RepositoryRelativePath -Path $file.FullName
                Id   = $id
            }
        )
    }

    return @($records)
}

function Get-InventoryIds {
    if (-not (Test-Path -LiteralPath $inventoryPath -PathType Leaf)) {
        return @()
    }

    $records = New-Object System.Collections.Generic.List[object]

    $inventory = Import-Csv -LiteralPath $inventoryPath

    foreach ($row in $inventory) {
        if ([string]::IsNullOrWhiteSpace($row.Id)) {
            continue
        }

        $records.Add(
            [PSCustomObject]@{
                File = $row.File
                Id   = $row.Id
            }
        )
    }

    return @($records)
}

function Test-IdCollision {
    param(
        [Parameter(Mandatory = $true)]
        [string]$ProposedId,

        [Parameter(Mandatory = $true)]
        [string]$ProposedFile,

        [Parameter(Mandatory = $true)]
        [AllowEmptyCollection()]
        [object[]]$ExistingIds
    )

    $collisions = @(
        $ExistingIds |
        Where-Object {
            $_.Id -eq $ProposedId -and
            $_.File -ne $ProposedFile
        }
    )

    return @($collisions)
}

# ---------------------------------------------------------------------------
# Validate scope
# ---------------------------------------------------------------------------

if (-not (Test-Path -LiteralPath $reportDirectory)) {
    New-Item `
        -ItemType Directory `
        -Path $reportDirectory `
        -Force |
    Out-Null
}

function Get-MigrationCandidateFiles {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Directory,

        [Parameter(Mandatory = $true)]
        [string]$IdPattern,

        [Parameter(Mandatory = $true)]
        [string]$ExpectedObjectType
    )

    $candidateFiles = @()

    $markdownFiles = @(
        Get-MarkdownFiles -Directory $Directory
    )

    foreach ($file in $markdownFiles) {
        $text = [System.IO.File]::ReadAllText($file.FullName)
        $frontMatter = Get-FrontMatter -Text $text

        if ($null -eq $frontMatter) {
            continue
        }

        $currentId = Get-YamlScalarValue `
            -Yaml $frontMatter.Yaml `
            -FieldName "id"

        $currentObjectType = Get-YamlScalarValue `
            -Yaml $frontMatter.Yaml `
            -FieldName "object_type"

        $missingBothFields = (
            [string]::IsNullOrWhiteSpace($currentId) -and
            [string]::IsNullOrWhiteSpace($currentObjectType)
        )

        $alreadyManagedByWave = (
            $currentId -match $IdPattern -and
            $currentObjectType -eq $ExpectedObjectType
        )

        if ($missingBothFields -or $alreadyManagedByWave) {
            $candidateFiles += $file
        }
    }

    $sortedCandidates = @(
        $candidateFiles |
        Sort-Object {
            Get-RepositoryRelativePath -Path $_.FullName
        }
    )

    return $sortedCandidates
}

$trainingFiles = Get-MigrationCandidateFiles `
    -Directory $trainingDirectory `
    -IdPattern '^LRN-\d{3}$' `
    -ExpectedObjectType "learning-record"

$sourceNoteFiles = Get-MigrationCandidateFiles `
    -Directory $sourceNotesDirectory `
    -IdPattern '^SRC-\d{3}$' `
    -ExpectedObjectType "source-note"

if ($trainingFiles.Count -ne $expectedTrainingCount) {
    throw (
        "Expected {0} training Markdown files, but found {1}. " +
        "No files were modified."
    ) -f $expectedTrainingCount, $trainingFiles.Count
}

if ($sourceNoteFiles.Count -ne $expectedSourceNoteCount) {
    throw (
        "Expected {0} source-note Markdown files, but found {1}. " +
        "No files were modified."
    ) -f $expectedSourceNoteCount, $sourceNoteFiles.Count
}

# ---------------------------------------------------------------------------
# Build deterministic assignments
# ---------------------------------------------------------------------------

$assignments = New-Object System.Collections.Generic.List[object]

for ($index = 0; $index -lt $trainingFiles.Count; $index++) {
    $assignments.Add(
        [PSCustomObject]@{
            FileObject         = $trainingFiles[$index]
            File               = Get-RepositoryRelativePath `
                -Path $trainingFiles[$index].FullName
            ProposedId         = "LRN-{0:D3}" -f ($index + 1)
            ProposedObjectType = "learning-record"
        }
    )
}

for ($index = 0; $index -lt $sourceNoteFiles.Count; $index++) {
    $assignments.Add(
        [PSCustomObject]@{
            FileObject         = $sourceNoteFiles[$index]
            File               = Get-RepositoryRelativePath `
                -Path $sourceNoteFiles[$index].FullName
            ProposedId         = "SRC-{0:D3}" -f ($index + 1)
            ProposedObjectType = "source-note"
        }
    )
}

# ---------------------------------------------------------------------------
# Load collision sources
# ---------------------------------------------------------------------------

$currentRepositoryIds = @(Get-CurrentRepositoryIds)
$inventoryIds = @(Get-InventoryIds)

$allExistingIds = @(
    $currentRepositoryIds
    $inventoryIds
)

$duplicateCurrentIds = @(
    $currentRepositoryIds |
    Group-Object Id |
    Where-Object {
        $_.Count -gt 1
    }
)

if ($duplicateCurrentIds.Count -gt 0) {
    Write-Warning "Duplicate IDs already exist in current Markdown files:"

    $duplicateCurrentIds |
        Select-Object Count, Name |
        Format-Table -AutoSize

    throw "Existing duplicate IDs must be resolved before this migration."
}

# ---------------------------------------------------------------------------
# Prepare backup location when applying
# ---------------------------------------------------------------------------

$backupRoot = $null

if ($Apply) {
    $timestamp = Get-Date -Format "yyyyMMdd-HHmmss"

    $backupRoot = Join-Path `
        $repositoryRoot `
        "reports\architecture-review\backups\career-development-wave1-$timestamp"

    New-Item `
        -ItemType Directory `
        -Path $backupRoot `
        -Force |
    Out-Null
}

# ---------------------------------------------------------------------------
# Review and optionally apply assignments
# ---------------------------------------------------------------------------

$results = New-Object System.Collections.Generic.List[object]
$blockingIssues = 0
$changedFiles = 0
$alreadyCorrectFiles = 0

foreach ($assignment in $assignments) {
    $file = $assignment.FileObject
    $relativePath = $assignment.File
    $proposedId = $assignment.ProposedId
    $proposedObjectType = $assignment.ProposedObjectType

    $text = [System.IO.File]::ReadAllText($file.FullName)
    $newLine = Get-PreferredNewLine -Text $text
    $frontMatter = Get-FrontMatter -Text $text

    $title = ""
    $status = ""
    $currentId = ""
    $currentObjectType = ""
    $action = ""
    $result = ""

    if ($null -eq $frontMatter) {
        $action = "Blocked"
        $result = "Missing or unclosed YAML frontmatter"
        $blockingIssues++
    }
    else {
        $title = Get-YamlScalarValue `
            -Yaml $frontMatter.Yaml `
            -FieldName "title"

        $status = Get-YamlScalarValue `
            -Yaml $frontMatter.Yaml `
            -FieldName "status"

        $currentId = Get-YamlScalarValue `
            -Yaml $frontMatter.Yaml `
            -FieldName "id"

        $currentObjectType = Get-YamlScalarValue `
            -Yaml $frontMatter.Yaml `
            -FieldName "object_type"

        $idExists = Test-YamlFieldExists `
            -Yaml $frontMatter.Yaml `
            -FieldName "id"

        $objectTypeExists = Test-YamlFieldExists `
            -Yaml $frontMatter.Yaml `
            -FieldName "object_type"

        $collisions = @(
            Test-IdCollision `
                -ProposedId $proposedId `
                -ProposedFile $relativePath `
                -ExistingIds $allExistingIds
        )

        if ($collisions.Count -gt 0) {
            $collisionFiles = (
                $collisions |
                Select-Object -ExpandProperty File -Unique
            ) -join "; "

            $action = "Blocked"
            $result = "ID collision with: $collisionFiles"
            $blockingIssues++
        }
        elseif (
            $idExists -and
            -not [string]::IsNullOrWhiteSpace($currentId) -and
            $currentId -ne $proposedId
        ) {
            $action = "Blocked"
            $result = (
                "Existing ID '{0}' does not match proposed ID '{1}'"
            ) -f $currentId, $proposedId

            $blockingIssues++
        }
        elseif (
            $objectTypeExists -and
            -not [string]::IsNullOrWhiteSpace($currentObjectType) -and
            $currentObjectType -ne $proposedObjectType
        ) {
            $action = "Blocked"
            $result = (
                "Existing object_type '{0}' does not match proposed " +
                "object_type '{1}'"
            ) -f $currentObjectType, $proposedObjectType

            $blockingIssues++
        }
        elseif (
            $currentId -eq $proposedId -and
            $currentObjectType -eq $proposedObjectType
        ) {
            $action = "No change"
            $result = "Metadata already correct"
            $alreadyCorrectFiles++
        }
        elseif ($idExists -or $objectTypeExists) {
            $action = "Blocked"
            $result = (
                "One or both metadata fields already exist but are empty " +
                "or incomplete; manual review required"
            )

            $blockingIssues++
        }
        else {
            $action = if ($Apply) {
                "Apply"
            }
            else {
                "Proposed"
            }

            if ($Apply) {
                $backupPath = Join-Path $backupRoot $relativePath
                $backupDirectory = Split-Path -Parent $backupPath

                if (-not (Test-Path -LiteralPath $backupDirectory)) {
                    New-Item `
                        -ItemType Directory `
                        -Path $backupDirectory `
                        -Force |
                    Out-Null
                }

                Copy-Item `
                    -LiteralPath $file.FullName `
                    -Destination $backupPath `
                    -Force

                $updatedYaml = Add-MetadataFields `
                    -Yaml $frontMatter.Yaml `
                    -Id $proposedId `
                    -ObjectType $proposedObjectType `
                    -NewLine $newLine

                $updatedText = (
                    "---" +
                    $newLine +
                    $updatedYaml +
                    $newLine +
                    "---" +
                    $frontMatter.Body
                )

                $utf8WithoutBom = New-Object System.Text.UTF8Encoding($false)

                [System.IO.File]::WriteAllText(
                    $file.FullName,
                    $updatedText,
                    $utf8WithoutBom
                )

                $result = "Metadata added; backup created"
                $changedFiles++
            }
            else {
                $result = "Ready for migration"
            }
        }
    }

    $results.Add(
        [PSCustomObject]@{
            File               = $relativePath
            ProposedId         = $proposedId
            ProposedObjectType = $proposedObjectType
            CurrentTitle       = $title
            CurrentStatus      = $status
            CurrentId          = $currentId
            CurrentObjectType  = $currentObjectType
            Action             = $action
            Result             = $result
        }
    )
}

# ---------------------------------------------------------------------------
# Export report
# ---------------------------------------------------------------------------

$results |
    Sort-Object File |
    Export-Csv `
        -LiteralPath $reportPath `
        -NoTypeInformation `
        -Encoding UTF8

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

Write-Host ""
Write-Host "=== Career Development Metadata Wave 1 ==="
Write-Host ""

if ($Apply) {
    Write-Host "Mode: APPLY"
}
else {
    Write-Host "Mode: DRY RUN"
}

Write-Host "Training files reviewed: $($trainingFiles.Count)"
Write-Host "Source-note files reviewed: $($sourceNoteFiles.Count)"
Write-Host "Total assignments reviewed: $($results.Count)"
Write-Host "Blocking issues: $blockingIssues"
Write-Host "Already correct: $alreadyCorrectFiles"

if ($Apply) {
    Write-Host "Files changed: $changedFiles"
    Write-Host "Backup directory: $backupRoot"
}
else {
    $readyCount = @(
        $results |
        Where-Object {
            $_.Action -eq "Proposed"
        }
    ).Count

    Write-Host "Files ready to migrate: $readyCount"
}

Write-Host "Assignment report: $reportPath"
Write-Host ""

if ($blockingIssues -gt 0) {
    Write-Warning (
        "Blocking issues were found. Review the assignment report. " +
        "No blocked file was modified."
    )

    exit 1
}

if (-not $Apply) {
    Write-Host "Dry run completed successfully."
    Write-Host "Review the report before running with -Apply."
}
else {
    Write-Host "Migration completed successfully."
}