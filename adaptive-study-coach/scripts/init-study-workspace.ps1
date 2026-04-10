param(
    [string]$Workspace = (Get-Location).Path,
    [switch]$Force
)

$skillRoot = Split-Path -Parent $PSScriptRoot
$templateDir = Join-Path $skillRoot "assets\\templates"
$studyDir = Join-Path $Workspace ".study"

if (-not (Test-Path $templateDir)) {
    throw "Template directory not found: $templateDir"
}

New-Item -ItemType Directory -Force $studyDir | Out-Null

$files = @(
    @{ Source = "profile.md"; Destination = "profile.md" },
    @{ Source = "log.md"; Destination = "log.md" },
    @{ Source = "review-queue.md"; Destination = "review-queue.md" },
    @{ Source = "prompt-playbook.md"; Destination = "prompt-playbook.md" }
)

foreach ($file in $files) {
    $sourcePath = Join-Path $templateDir $file.Source
    $destinationPath = Join-Path $studyDir $file.Destination

    if ((Test-Path $destinationPath) -and -not $Force) {
        Write-Output "Skip existing file: $destinationPath"
        continue
    }

    Copy-Item -Path $sourcePath -Destination $destinationPath -Force
    Write-Output "Wrote: $destinationPath"
}
