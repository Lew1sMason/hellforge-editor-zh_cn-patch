param(
    [Parameter(ParameterSetName='Inspection')][switch]$Inspection,
    [Parameter(ParameterSetName='Views')][switch]$Views
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$build = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../build/editor-0.4.2')).Path
$variant = if ($Views) { 'views' } elseif ($Inspection) { 'inspection' } else { 'detail' }
$project = Join-Path $build "$variant-source"
$editor = Join-Path $project 'native/editor'
$zig = Join-Path $build 'tools/zig-x86_64-windows-0.17.0/zig.exe'
$imgui = Join-Path $build 'tools/imgui-1.91.9b'
$objects = Join-Path $build 'source/artifacts/editor/obj'
$dest = Join-Path $build "browse-$variant"
$env:ZIG_GLOBAL_CACHE_DIR = Join-Path $build 'zig-global-cache'
$env:ZIG_LOCAL_CACHE_DIR = Join-Path $build 'zig-local-cache'
$common = @('-target', 'x86_64-windows-gnu', '-O2', '-std=c++17', '-fno-exceptions', '-fno-rtti',
    '-I', (Join-Path $project 'native/mod-sdk'), '-I', $imgui, '-I', (Join-Path $imgui 'backends'),
    '-DIMGUI_DISABLE_OBSOLETE_FUNCTIONS', "-ffile-prefix-map=$project=.")

function Invoke-ZigLink([string[]]$linkArguments) {
    $linker = [Diagnostics.ProcessStartInfo]::new($zig)
    $linker.UseShellExecute = $false
    $linker.Environment['TMP'] = Join-Path $build 'link-tmp'
    $linker.Environment['TEMP'] = Join-Path $build 'link-tmp'
    foreach ($argument in $linkArguments) { $linker.ArgumentList.Add($argument) }
    $link = [Diagnostics.Process]::Start($linker)
    $link.WaitForExit()
    if ($link.ExitCode) { throw "Zig linker returned $($link.ExitCode)." }
}

$editorOrder = @('editor', 'app', 'app_values', 'app_staging', 'app_widgets', 'app_page', 'app_presets',
    'app_mods_logs', 'app_sync', 'app_lobbies', 'app_keys', 'app_browse', 'app_views', 'canvas', 'catalog',
    'icons', 'json', 'local_stats', 'sounds')
$rebuild = @('canvas', 'app_browse')
if ($Views) { $rebuild += 'editor', 'app_keys', 'app_page', 'app_views', 'app_mods_logs', 'app_presets', 'app_staging', 'app_values' }
$editorObjects = foreach ($name in $editorOrder) {
    if ($name -in $rebuild) {
        $object = Join-Path $dest "$name.o"
        & $zig c++ @common -Wall -Werror -Wno-unused-parameter -c (Join-Path $editor "$name.cpp") -o $object
        $object
    } else {
        (Get-Item -LiteralPath (Join-Path $build "objects-baseline/$name.o")).FullName
    }
}
$core = @('imgui', 'imgui_draw', 'imgui_tables', 'imgui_widgets') | ForEach-Object { Join-Path $objects "$_.o" }
$backends = @('imgui_demo', 'imgui_impl_win32', 'imgui_impl_dx11', 'imgui_impl_dx12') |
    ForEach-Object { Join-Path $objects "$_.o" }
$dll = Join-Path $dest 'hellforge_editor.dll'
Invoke-ZigLink (@('c++') + $common + @('-shared', '-s') + $editorObjects + $core + $backends +
    @('-ld3d11', '-ld3d12', '-ldxgi', '-ld3dcompiler_47', '-ldwmapi', '-lgdi32', '-lole32', '-luser32', '-limm32', '-o', $dll))

$testObject = Join-Path $dest 'check-browse-detail.o'
$testExe = Join-Path $dest 'check-browse-detail.exe'
& $zig c++ @common -I $dest -I $editor -c (Join-Path $PSScriptRoot 'check-browse-trial.cpp') -o $testObject
Invoke-ZigLink (@('c++', '-target', 'x86_64-windows-gnu', '-O2', $testObject, (Join-Path $dest 'canvas.o')) +
    $core + @('-o', $testExe))
$baseline = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot '../baseline.json') | ConvertFrom-Json
& $testExe $baseline.editor.installedDirectory
Get-FileHash -LiteralPath $dll -Algorithm SHA256
