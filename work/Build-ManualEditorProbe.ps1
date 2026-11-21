param([switch]$BrowseTrial)

$ErrorActionPreference = 'Stop'

$probeInfo = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'editor-0.4.2-font-probe.json') | ConvertFrom-Json
$preview = Join-Path $PSScriptRoot 'preview'
$packageName = 'HellForge-Editor-0.4.2-font-probe-dragdrop'
$payloadInfo = $probeInfo
$payload = Join-Path $preview 'editor-0.4.2-font-probe/probe/hellforge_editor.dll'
if ($BrowseTrial) {
    $packageName = 'HellForge-Editor-0.4.2-browse-trial-dragdrop'
    $payloadInfo = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'trial/browse-trial.json') | ConvertFrom-Json
    $payload = Join-Path $PSScriptRoot 'build/editor-0.4.2/browse-trial/hellforge_editor.dll'
}
if ((Get-FileHash -LiteralPath $payload).Hash -ne $payloadInfo.probeSha256) {
    throw 'The Editor DLL failed SHA-256 verification.'
}

$package = New-Item -ItemType Directory -Path (Join-Path $preview $packageName)
$templates = Join-Path $PSScriptRoot 'manual-package'
Copy-Item -LiteralPath (Join-Path $templates 'support') -Destination $package.FullName -Recurse
foreach ($name in 'install.bat', '备份.bat', '卸载探针.bat', '使用说明.txt') {
    Copy-Item -LiteralPath (Join-Path $templates $name) -Destination $package.FullName
}
if ($BrowseTrial) {
    $installer = Join-Path $package.FullName 'install.bat'
    $installerText = [IO.File]::ReadAllText($installer).Replace($probeInfo.probeSha256, $payloadInfo.probeSha256)
    [IO.File]::WriteAllText($installer, $installerText)
    $instructions = Join-Path $package.FullName '使用说明.txt'
    $guide = [IO.File]::ReadAllText($instructions).Replace('中文显示探针', '浏览页简中试译')
    $guide = $guide.Replace('“中文验证”，相邻页签可以点击且没有重叠。', ('“{0}”，检查顶部页签、浏览页按钮、列头和按键提示。' -f $payloadInfo.probeText))
    [IO.File]::WriteAllText($instructions, $guide)
}

$targetPaths = @('app\bundled-mods\hellforge-editor\hellforge_editor.dll', 'mods\hellforge-editor\hellforge_editor.dll')
$hashLines = foreach ($path in $targetPaths) {
    $destination = Join-Path $package.FullName "payload\$path"
    New-Item -ItemType Directory -Path (Split-Path -Parent $destination) | Out-Null
    Copy-Item -LiteralPath $payload -Destination $destination
    "$path $($payloadInfo.originalSha256) $($payloadInfo.probeSha256)"
}
$hashLines | Set-Content -LiteralPath (Join-Path $package.FullName 'support/hashes.txt') -Encoding Ascii

$archive = "$($package.FullName).zip"
Compress-Archive -LiteralPath $package.FullName -DestinationPath $archive
Get-Item -LiteralPath $archive | Select-Object FullName, Length
