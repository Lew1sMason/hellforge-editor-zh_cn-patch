param([ValidateSet('install','uninstall')]$Mode, [string]$Root)
$ErrorActionPreference = 'Stop'
$sha = [Security.Cryptography.SHA256]::Create()
$target = Join-Path $Root 'mods\hellforge-editor'
$backup = Join-Path $PSScriptRoot 'backup'
$manifest = Get-Content -LiteralPath "$PSScriptRoot\manifest.json" -Raw | ConvertFrom-Json

function Get-EditorDigest($Path) {
    if (Test-Path -LiteralPath $Path -PathType Leaf) {
        return [BitConverter]::ToString($sha.ComputeHash([IO.File]::ReadAllBytes($Path))).Replace("-", "")
    }
    if (Test-Path -LiteralPath $Path) { throw "Expected a file: $Path" }
    return 'absent'
}

function Copy-EditorFile($Source, $Destination, $Expected) {
    [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($Destination)) | Out-Null
    [IO.File]::Copy($Source, $Destination, $true)
    if ((Get-EditorDigest $Destination) -ne $Expected) { throw "Copy failed: $Destination" }
}

foreach ($item in $manifest.baseline) {
    if ((Get-EditorDigest "$target\$($item.name)") -ne $item.hash) {
        throw "Wrong Editor build or installation folder: $target"
    }
}
$changes = foreach ($item in $manifest.files) {
    $name = $item.name
    if ($name -notmatch '^(editor-catalog-[a-z]+\.json|translations/zh-cn\.tsv)$') { throw "Invalid path: $name" }
    $current = Get-EditorDigest "$target\$name"
    if ($current -notin @($item.original, $item.localized)) { throw "Unexpected file: $target\$name" }
    if ($item.original -ne 'absent') {
        $saved = Get-EditorDigest "$backup\$name"
        if ($saved -ne $item.original -and ($current -ne $item.original -or $saved -ne 'absent')) {
            throw "Missing or damaged backup: $name"
        }
    }
    if ($Mode -eq 'install') {
        if ((Get-EditorDigest "$PSScriptRoot\payload\$name") -ne $item.localized) { throw "Bad payload: $name" }
        if ($current -ne $item.localized) { $item }
    } elseif ($current -ne $item.original) { $item }
}
if ($Mode -eq 'install') {
    foreach ($item in $changes) {
        $name = $item.name
        if ($item.original -ne 'absent' -and !(Test-Path -LiteralPath "$backup\$name")) {
            Copy-EditorFile "$target\$name" "$backup\$name" $item.original
        }
    }
}
function Restore-EditorFile($Item) {
    $name = $Item.name
    if ($Item.original -eq 'absent') {
        if (Test-Path -LiteralPath "$target\$name") { Remove-Item -LiteralPath "$target\$name" }
    } else {
        Copy-EditorFile "$backup\$name" "$target\$name" $Item.original
    }
}
if ($Mode -eq 'install') {
    try {
        foreach ($item in $changes) {
            $name = $item.name
            Copy-EditorFile "$PSScriptRoot\payload\$name" "$target\$name" $item.localized
        }
    } catch {
        foreach ($item in $changes) { Restore-EditorFile $item }
        throw
    }
} else {
    foreach ($item in $changes) { Restore-EditorFile $item }
}
Write-Host "$Mode OK. Files changed: $(@($changes).Count)"
