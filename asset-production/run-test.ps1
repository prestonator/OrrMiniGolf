param(
    [string]$Blender = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe',
    [string]$Source = (Join-Path $PSScriptRoot '..\public\homestead.glb')
)
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $Blender -PathType Leaf)) { throw "Blender not found: $Blender" }
if (-not (Test-Path -LiteralPath $Source -PathType Leaf)) { throw "GLB not found: $Source" }
$runName = 'test-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + [guid]::NewGuid().ToString('N').Substring(0, 8)
$outputPath = Join-Path $PSScriptRoot "test-output\$runName"
$sourceHash = (Get-FileHash -LiteralPath $Source -Algorithm SHA256).Hash
$previousExtensions = $env:BLENDER_USER_EXTENSIONS
$env:BLENDER_USER_EXTENSIONS = Join-Path $PSScriptRoot 'test-output\blender-extensions'
New-Item -ItemType Directory -Force -Path $env:BLENDER_USER_EXTENSIONS | Out-Null
try {
    & $Blender --background --factory-startup --python-exit-code 1 --python (Join-Path $PSScriptRoot 'scripts\create_test_asset.py') -- --source $Source --output $outputPath
    if ($LASTEXITCODE -ne 0) { throw "Blender creation failed with exit code $LASTEXITCODE" }
    & $Blender --background --factory-startup --python-exit-code 1 --python (Join-Path $PSScriptRoot 'scripts\verify_test_asset.py') -- --output $outputPath
    if ($LASTEXITCODE -ne 0) { throw "Blender verification failed with exit code $LASTEXITCODE" }
} finally {
    $env:BLENDER_USER_EXTENSIONS = $previousExtensions
    if ((Get-FileHash -LiteralPath $Source -Algorithm SHA256).Hash -ne $sourceHash) { throw 'Source GLB changed during test' }
}
Write-Host "Verified Blender workflow: $outputPath"
