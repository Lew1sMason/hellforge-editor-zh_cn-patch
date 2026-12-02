param(
    [string]$Dll,
    [ValidatePattern('^run-[a-z0-9-]+$')][string]$RunName = 'run-equipment',
    [switch]$FactionNames,
    [switch]$EntityNames,
    [switch]$Spawning,
    [switch]$Effects,
    [switch]$EffectsIme
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$build = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../build/editor-0.4.2')).Path
$inspection = Join-Path $build 'inspection-sweep'
$run = Join-Path $inspection $RunName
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
    open = @()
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

$nameDraft = Import-Csv -LiteralPath (Join-Path $PSScriptRoot 'catalog-equipment-names-draft.csv')
$secondary = $nameDraft | Where-Object id -CEQ 'weapons/P-2 Peacemaker'
$previousQuery = $env:HF_INSPECTION_SECONDARY_QUERY
try {
    $env:HF_INSPECTION_SECONDARY_QUERY = $secondary.translation.Split(' ', 2)[1]
    $mode = if ($EffectsIme) { '--effects-ime' } elseif ($Effects) { '--effects' } elseif ($Spawning) { '--spawning' } elseif ($EntityNames) { '--entity-names' } elseif ($FactionNames) { '--faction-names' } else { '--equipment' }
    & (Join-Path $run 'inspect-overlay.exe') (Join-Path $run 'hellforge_editor.dll') $catalog $screenshots $mode
} finally {
    $env:HF_INSPECTION_SECONDARY_QUERY = $previousQuery
}

$open = (Get-Content -Raw -LiteralPath (Join-Path $catalog 'editor-settings.json') | ConvertFrom-Json).open
$samples = if ($Effects -or $EffectsIme) {
    ,@('statuses', 'statuses/Acid Splash')
    ,@('explosions', 'explosions/B-100 Portable Hellbomb (behavior)')
    ,@('projectiles', 'projectiles/106')
    ,@('damage', 'damage/107')
} elseif ($Spawning) {
    ,@('difficulty', 'difficulty/3')
    ,@('rosters', 'rosters/automatons/row_43')
    ,@('compositions', 'compositions/automatons/family_1/row_0')
    ,@('demolition', 'demolition/Hellbomb')
} elseif ($FactionNames -or $EntityNames) {
    ,@('terminids', 'enemies/warrior_big_tier2')
    ,@('automatons', 'enemies/assault_walker')
    ,@('illuminate', 'enemies/beamer_champion')
    if ($EntityNames) {
        ,@('structures', 'enemies/il_obj_asset_weather_device_core')
        ,@('entities', 'enemies/health_pack_rack')
    }
} else {
    @(@('primary', 'weapons/AR-59 Suppressor'), @('secondary', 'weapons/P-2 Peacemaker'),
        @('secondary', 'weapons/P-34 Breacher'), @('offensive', 'stratagems/Orbital Railcannon Strike'),
        @('offensive', 'stratagems/Eagle Strafing Run'), @('defensive', 'stratagems/A/MG-43 Machine Gun Sentry'),
        @('defensive', 'stratagems/FX-12 Shield Generator Relay'), @('defensive', 'stratagems/MD-6 Anti-Personnel Minefield'),
        @('support', 'stratagems/M-105 Stalwart'), @('support', 'stratagems/GR-8 Recoilless Rifle'),
        @('backpacks', 'stratagems/B-1 Supply Pack'), @('backpacks', 'stratagems/LIFT-182 Warp Pack'),
        @('support', 'stratagems/FAF-14 Spear'), @('vehicles', 'stratagems/EXO-45 Patriot Exosuit'),
        @('vehicles', 'stratagems/TD-110 Maelstrom'), @('vehicles', 'vehicles/GATER Oil Rig'),
        @('mission', 'stratagems/Resupply'), @('boosters', 'boosters/Armed Resupply Pods'),
        @('helldiver', 'helldiver/Helldiver'), @('perks', 'perks/Adreno-Defibrillator'),
        @('throwables', 'throwables/G-10 Incendiary'))
}
foreach ($sample in $samples) {
    $category, $id = $sample
    $objects = (Get-Content -Raw -LiteralPath (Join-Path $catalog "editor-catalog-$category.json") | ConvertFrom-Json).objects
    $object = $objects | Where-Object id -CEQ $id
    if (!$object) { throw "Inspection catalog is missing $id." }
    $keys = foreach ($group in $object.page) {
        if ($group.plain) { continue }
        "$id|$($group.key)"
        if (!$group.flat) {
            foreach ($part in $group.subs) {
                if (!$part.fold) { "$id|$($part.key)" }
            }
        }
    }
    $missing = @($keys | Where-Object { $_ -cnotin $open })
    if ($missing.Count) { throw "Ctrl+Down did not open $($missing -join ', ')." }
    Write-Output "Ctrl+Down opened $(@($keys).Count) groups and subgroups for $id."
}
