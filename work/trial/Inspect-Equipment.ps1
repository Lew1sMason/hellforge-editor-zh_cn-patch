param([string]$Dll)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$build = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../build/editor-0.4.2')).Path
$inspection = Join-Path $build 'inspection-sweep'
$run = Join-Path $inspection 'run-equipment'
$source = Join-Path $inspection 'run-views/catalog'
$catalog = Join-Path $run 'catalog'
$presets = Join-Path $catalog 'presets'
$screenshots = Join-Path $run 'screenshots'
if (!$Dll) { $Dll = Join-Path $build 'browse-views/hellforge_editor.dll' }
$Dll = (Resolve-Path -LiteralPath $Dll).Path

New-Item -ItemType Directory -Path $presets,$screenshots -Force | Out-Null
Copy-Item -LiteralPath $Dll -Destination (Join-Path $run 'hellforge_editor.dll') -Force
Copy-Item -LiteralPath (Join-Path $inspection 'inspect-overlay.exe'),(Join-Path $PSScriptRoot 'open-inspection.bat') -Destination $run -Force
Get-ChildItem -LiteralPath $source -File | Where-Object {
    $_.Name -like 'editor-catalog*.json' -or $_.Extension -eq '.ttf' -or $_.Name -eq 'game-icons.bin'
} | Copy-Item -Destination $catalog -Force

$settings = @{
    ui_sounds = $false
    open = @(
        'weapons/AR-59 Suppressor|c|fire',
        'weapons/AR-59 Suppressor|c|fire|Handling',
        'weapons/AR-59 Suppressor|c|fire|Fire',
        'weapons/AR-59 Suppressor|c|fire|Fire mode',
        'weapons/P-2 Peacemaker|c|ammo',
        'weapons/P-2 Peacemaker|c|ammo|Ammunition'
    )
}
$settings | ConvertTo-Json -Compress |
    Set-Content -LiteralPath (Join-Path $catalog 'editor-settings.json') -Encoding utf8NoBOM

$preset = @{
    format = 'hd2r-editor-preset'
    version = 1
    name = 'Equipment inspection fixture'
    editor = '1.0.0'
    runtime = '0.40.0'
    fields = @(@{ key = 'pw|AR-59 Suppressor|weapon.ergonomics'; value = 41 })
}
$preset | ConvertTo-Json -Depth 4 -Compress |
    Set-Content -LiteralPath (Join-Path $presets 'editor-equipment.hd2rpreset.json') -Encoding utf8NoBOM

& (Join-Path $run 'inspect-overlay.exe') (Join-Path $run 'hellforge_editor.dll') $catalog $screenshots --equipment
