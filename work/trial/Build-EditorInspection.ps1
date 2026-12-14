param([switch]$Sweep)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$build = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../build/editor-0.4.2')).Path
$outputPath = if ($Sweep) { Join-Path $build 'inspection-sweep' } else { Join-Path $PSScriptRoot '../preview/browse-inspection' }
$preview = (New-Item -Force -ItemType Directory -Path $outputPath).FullName
$zig = Join-Path $build 'tools/zig-x86_64-windows-0.17.0/zig.exe'
$minHook = Join-Path $build 'tools/minhook-1.3.4'
$env:ZIG_GLOBAL_CACHE_DIR = Join-Path $build 'zig-global-cache'
$env:ZIG_LOCAL_CACHE_DIR = Join-Path $build 'zig-local-cache'
$include = Join-Path $minHook 'include'
$objects = foreach ($name in 'buffer', 'hook', 'trampoline', 'hde/hde64') {
    $file = Join-Path $build ('browse-detail/inspection-' + (Split-Path -Leaf $name) + '.o')
    if (!(Test-Path -LiteralPath $file)) {
        & $zig cc -target x86_64-windows-gnu -O1 -w -I $include -c (Join-Path $minHook "src/$name.c") -o $file
    }
    $file
}
$object = if ($Sweep) { Join-Path $preview 'inspect-overlay.o' } else { Join-Path $build 'browse-detail/inspect-overlay.o' }
& $zig c++ -target x86_64-windows-gnu -O1 -std=c++17 -Wall -Werror -Wno-unused-parameter -I $include `
    -I (Join-Path $build 'source/native/editor') -I (Join-Path $build 'source/native/mod-sdk') `
    -c (Join-Path $PSScriptRoot 'inspect-overlay.cpp') -o $object
$exe = Join-Path $preview 'inspect-overlay.exe'
$linker = [Diagnostics.ProcessStartInfo]::new($zig)
$linker.UseShellExecute = $false
$linker.Environment['TMP'] = Join-Path $build 'link-tmp'
$linker.Environment['TEMP'] = Join-Path $build 'link-tmp'
foreach ($option in @('c++','-target','x86_64-windows-gnu','-O1','-mwindows',$object) + $objects +
    @('-ld3d11','-ld3d12','-ldxgi','-lgdi32','-limm32','-lcrypt32','-o',$exe)) { $linker.ArgumentList.Add($option) }
$link = [Diagnostics.Process]::Start($linker)
$link.WaitForExit()
if ($link.ExitCode) { throw "Inspection linker returned $($link.ExitCode)." }
if (!$Sweep) { Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'open-inspection.bat') -Destination $preview -Force }
Get-Item -LiteralPath $exe
