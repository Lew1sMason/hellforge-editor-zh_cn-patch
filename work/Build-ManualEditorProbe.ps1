$ErrorActionPreference = 'Stop'

$probeInfo = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'editor-0.4.2-font-probe.json') | ConvertFrom-Json
$preview = Join-Path $PSScriptRoot 'preview'
$probe = Join-Path $preview 'editor-0.4.2-font-probe/probe/hellforge_editor.dll'
if ((Get-FileHash -LiteralPath $probe).Hash -ne $probeInfo.probeSha256) {
    throw 'The Editor probe DLL failed SHA-256 verification.'
}

$package = New-Item -ItemType Directory -Path (Join-Path $preview 'HellForge-Editor-0.4.2-font-probe-dragdrop')
$templates = Join-Path $PSScriptRoot 'manual-package'
Copy-Item -LiteralPath (Join-Path $templates 'support') -Destination $package.FullName -Recurse
foreach ($name in 'install.bat', '备份.bat', '卸载探针.bat', '使用说明.txt') {
    Copy-Item -LiteralPath (Join-Path $templates $name) -Destination $package.FullName
}

$targetPaths = @('app\bundled-mods\hellforge-editor\hellforge_editor.dll', 'mods\hellforge-editor\hellforge_editor.dll')
$hashLines = foreach ($path in $targetPaths) {
    $destination = Join-Path $package.FullName "payload\$path"
    New-Item -ItemType Directory -Path (Split-Path -Parent $destination) | Out-Null
    Copy-Item -LiteralPath $probe -Destination $destination
    "$path $($probeInfo.originalSha256) $($probeInfo.probeSha256)"
}
$hashLines | Set-Content -LiteralPath (Join-Path $package.FullName 'support/hashes.txt') -Encoding Ascii

$archive = "$($package.FullName).zip"
Compress-Archive -LiteralPath $package.FullName -DestinationPath $archive
Get-Item -LiteralPath $archive | Select-Object FullName, Length
