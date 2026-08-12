<#
.SYNOPSIS
Runs the canonical Python repository-validator CLI.

.DESCRIPTION
Locates Python 3.11 and the Package 1 source tree, passes every caller argument
to the Python module unchanged, streams its output, and returns its exit code.
#>

[CmdletBinding(PositionalBinding = $false)]
param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ValidatorArguments
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$pythonLauncher = Get-Command "py" -ErrorAction SilentlyContinue
if ($null -eq $pythonLauncher) {
    [Console]::Error.WriteLine(
        "Python launcher 'py' was not found; Python 3.11 is required."
    )
    exit 3
}

& $pythonLauncher.Source -3.11 -c "import sys" 2>$null
if ($LASTEXITCODE -ne 0) {
    [Console]::Error.WriteLine("Python 3.11 is not available through 'py -3.11'.")
    exit 3
}

$repositoryRoot = Split-Path -Parent $PSScriptRoot
$sourcePath = Join-Path $repositoryRoot "tools\repository-validator\src"
$packagePath = Join-Path $sourcePath "repository_validator"
if (-not (Test-Path -LiteralPath $packagePath -PathType Container)) {
    [Console]::Error.WriteLine(
        "Repository validator package was not found: $packagePath"
    )
    exit 3
}

$previousPythonPath = $env:PYTHONPATH
try {
    if ([string]::IsNullOrEmpty($previousPythonPath)) {
        $env:PYTHONPATH = $sourcePath
    }
    else {
        $env:PYTHONPATH = (
            "$sourcePath$([IO.Path]::PathSeparator)$previousPythonPath"
        )
    }

    & $pythonLauncher.Source -3.11 -m repository_validator @ValidatorArguments
    $exitCode = $LASTEXITCODE
}
finally {
    $env:PYTHONPATH = $previousPythonPath
}

exit $exitCode
