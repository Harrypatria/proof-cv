param([string]$Target = (Get-Location).Path)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Target = (Resolve-Path $Target).Path
$SourceSkill = Join-Path $Root 'skills/proof-cv'

function Test-SameTree([string]$Source, [string]$Destination) {
  $SourceFiles = @(Get-ChildItem -LiteralPath $Source -Recurse -File)
  $DestinationFiles = @(Get-ChildItem -LiteralPath $Destination -Recurse -File)
  if ($SourceFiles.Count -ne $DestinationFiles.Count) { return $false }
  foreach ($SourceFile in $SourceFiles) {
    $Relative = $SourceFile.FullName.Substring($Source.Length).TrimStart([IO.Path]::DirectorySeparatorChar)
    $DestinationFile = Join-Path $Destination $Relative
    if (!(Test-Path -LiteralPath $DestinationFile)) { return $false }
    if ((Get-FileHash -LiteralPath $SourceFile.FullName).Hash -ne (Get-FileHash -LiteralPath $DestinationFile).Hash) { return $false }
  }
  return $true
}

$Destinations = @(
  (Join-Path $Target '.agents/skills/proof-cv'),
  (Join-Path $Target '.claude/skills/proof-cv')
)
foreach ($Destination in $Destinations) {
  if (Test-Path -LiteralPath $Destination) {
    if (Test-SameTree $SourceSkill $Destination) {
      Write-Host "Already installed: $Destination"
      continue
    }
    throw "Refusing to overwrite existing path: $Destination. Move it aside and rerun."
  }
  New-Item -ItemType Directory -Force -Path (Split-Path -Parent $Destination) | Out-Null
  Copy-Item -Recurse $SourceSkill $Destination
}
foreach ($File in @('AGENTS.md','GEMINI.md')) {
  $Source = Join-Path $Root $File
  $Destination = Join-Path $Target $File
  if (!(Test-Path $Destination) -and ($Target -ne $Root)) { Copy-Item $Source $Destination }
}
Write-Host "Installed Proof CV skill into $Target"
