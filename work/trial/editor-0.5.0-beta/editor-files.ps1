param([ValidateSet('install','uninstall')]$Mode, [string]$Root)
$ErrorActionPreference = 'Stop'
$sha = [Security.Cryptography.SHA256]::Create()
$target = (Resolve-Path -LiteralPath $Root).Path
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

if ((Get-EditorDigest "$target/mods/hellforge-editor/editor-catalog.json") -ne $manifest.index) {
    throw "Wrong catalogue or installation folder: $target"
}
$statePath = "$backup/restore.json"
$state = $null
if (Test-Path -LiteralPath $statePath) {
    $state = Get-Content -LiteralPath $statePath -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($state.root -ne $target) { throw "Backup belongs to another installation" }
} elseif ($Mode -eq 'uninstall') {
    throw "Run uninstall from the folder containing the original backup"
}

$entries = foreach ($item in $manifest.files) {
    $name = $item.name
    if ($name -notmatch '^(mods/hellforge-editor/(editor-catalog-[a-z]+\.json|translations/zh-cn\.tsv|hellforge_editor\.dll)|app/bundled-mods/hellforge-editor/hellforge_editor\.dll)$') {
        throw "Invalid path: $name"
    }
    $current = Get-EditorDigest "$target/$name"
    $allowed = @($item.original, $item.localized)
    if ($item.r2) { $allowed += $item.r2 }
    if ($item.r6) { $allowed += $item.r6 }
    if ($current -notin $allowed) { throw "Unexpected file: $target/$name" }
    $original = $current
    if ($state) {
        $original = $state.files.$name
        if ($original -notin $allowed -or (Get-EditorDigest "$backup/$name") -ne $original) {
            throw "Missing or damaged backup: $name"
        }
    } elseif ($name.EndsWith('.dll') -and $current -eq $item.localized) {
        throw "Already installed. Use the package with your backup."
    }
    $payload = Join-Path "$PSScriptRoot/payload" ([IO.Path]::GetFileName($name))
    if ($Mode -eq 'install' -and (Get-EditorDigest $payload) -ne $item.localized) {
        throw "Bad payload: $name"
    }
    [pscustomobject]@{name=$name;original=$original;current=$current;localized=$item.localized;payload=$payload}
}
if (!$state) {
    $saved = @{}
    foreach ($entry in $entries) {
        $name = $entry.name
        if ($entry.original -ne 'absent') {
            Copy-EditorFile "$target/$name" "$backup/$name" $entry.original
        }
        $saved[$name] = $entry.original
    }
    @{root=$target;files=$saved} | ConvertTo-Json | Set-Content -LiteralPath $statePath -Encoding UTF8
}

function Restore-EditorFile($Item) {
    $name = $Item.name
    if ($Item.original -eq 'absent') {
        if (Test-Path -LiteralPath "$target/$name") { Remove-Item -LiteralPath "$target/$name" }
    } else {
        Copy-EditorFile "$backup/$name" "$target/$name" $Item.original
    }
}
if ($Mode -eq 'install') {
    $changes = @($entries | Where-Object { $_.current -ne $_.localized })
    try {
        foreach ($item in $changes) {
            Copy-EditorFile $item.payload "$target/$($item.name)" $item.localized
        }
    } catch {
        foreach ($item in $entries) {
            if ((Get-EditorDigest "$target/$($item.name)") -ne $item.original) { Restore-EditorFile $item }
        }
        throw
    }
} else {
    $changes = @($entries | Where-Object { $_.current -ne $_.original })
    foreach ($item in $changes) { Restore-EditorFile $item }
}
Write-Host "$Mode OK. Files changed: $($changes.Count)"
