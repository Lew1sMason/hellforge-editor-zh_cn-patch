param(
    [Parameter(Mandatory)][ValidateSet('Install', 'Restore')][string]$Action,
    [string]$PreviewRoot = (Join-Path $PSScriptRoot '../../DS-TranslationWorkspace/preview-0.4.0-beta-zhcn')
)

$ErrorActionPreference = 'Stop'
$preview = (Get-Item -LiteralPath $PreviewRoot).FullName
$baseline = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'baseline.json') | ConvertFrom-Json
$originalInstall = Join-Path $baseline.editor.installedDirectory '../..'
if ($preview -eq [IO.Path]::GetFullPath($originalInstall)) {
    throw 'Choose an existing preview installation.'
}
$build = Get-Content -Raw -LiteralPath (Join-Path $preview 'app/app-build.json') | ConvertFrom-Json
if ($build.commit -ne $baseline.hellforge.commit) { throw 'The preview must be HellForge 0.4.0-beta (d8a8b46).' }

$bundle = Join-Path $PSScriptRoot 'preview/editor-0.4.2-font-probe'
$manifest = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'editor-0.4.2-font-probe.json') | ConvertFrom-Json
$original = ($baseline.editor.bundledFiles | Where-Object name -eq 'hellforge_editor.dll').installedSha256
$filesByHash = @{
    $original = (Join-Path $bundle 'original/hellforge_editor.dll')
    $manifest.probeSha256 = (Join-Path $bundle 'probe/hellforge_editor.dll')
}
foreach ($hash in $filesByHash.Keys) {
    if ((Get-FileHash -LiteralPath $filesByHash[$hash]).Hash -ne $hash) {
        throw "The preview bundle failed verification: $($filesByHash[$hash])"
    }
}

$targets = foreach ($path in 'app/bundled-mods/hellforge-editor/hellforge_editor.dll', 'mods/hellforge-editor/hellforge_editor.dll') {
    $file = Get-Item -LiteralPath (Join-Path $preview $path)
    for ($item = $file; $null -ne $item; $item = if ($item -is [IO.FileInfo]) { $item.Directory } else { $item.Parent }) {
        if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Preview path is linked: $($item.FullName)" }
    }
    $hash = (Get-FileHash -LiteralPath $file.FullName).Hash
    if (!$filesByHash.ContainsKey($hash)) { throw "Unexpected DLL version: $($file.FullName)" }
    [pscustomobject]@{ Path = $file.FullName; Before = $hash }
}

function Set-VerifiedDll($TargetPath, $Hash) {
    $staged = Join-Path (Split-Path -Parent $TargetPath) ([IO.Path]::GetRandomFileName())
    try {
        [IO.File]::Copy($filesByHash[$Hash], $staged)
        if ((Get-FileHash -LiteralPath $staged).Hash -ne $Hash) { throw "Copy failed verification: $TargetPath" }
        [IO.File]::Move($staged, $TargetPath, $true)
    } finally {
        if (Test-Path -LiteralPath $staged) { Remove-Item -LiteralPath $staged }
    }
}

$desired = if ($Action -eq 'Install') { $manifest.probeSha256 } else { $original }
$changed = [Collections.Generic.List[object]]::new()
try {
    foreach ($target in $targets | Where-Object Before -ne $desired) {
        Set-VerifiedDll $target.Path $desired
        $changed.Add($target)
    }
} catch {
    foreach ($target in $changed) { Set-VerifiedDll $target.Path $target.Before }
    throw
}

Write-Output "$Action verified for both Editor DLLs in $preview"
