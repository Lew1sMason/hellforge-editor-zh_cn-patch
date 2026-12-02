param(
    [Parameter(Mandatory)][string]$Dll
)

$ErrorActionPreference = 'Stop'
$work = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$template = Join-Path $work 'manual-package'
$baseline = Get-Content -Raw -LiteralPath (Join-Path $work 'baseline.json') | ConvertFrom-Json
$dll = (Resolve-Path -LiteralPath $Dll).Path
$patched = (Get-FileHash -LiteralPath $dll -Algorithm SHA256).Hash
$original = $baseline.editor.bundledFiles | Where-Object name -eq 'hellforge_editor.dll'
$build = Join-Path $work "build/editor-$($baseline.editor.version)"
$name = "HellForge-Editor-$($baseline.editor.version)-zh-CN-F8-$($patched.Substring(0, 8))"
$package = Join-Path $build $name
$archive = "$package.zip"
if ((Test-Path -LiteralPath $package) -or (Test-Path -LiteralPath $archive)) {
    throw "Package already exists: $package"
}

$paths = @('app\bundled-mods\hellforge-editor\hellforge_editor.dll', 'mods\hellforge-editor\hellforge_editor.dll')
$originalHashes = @($original.bundledSha256, $original.installedSha256)
$manifest = for ($i = 0; $i -lt $paths.Count; $i++) {
    $target = Join-Path "$package/payload" $paths[$i]
    New-Item -ItemType Directory -Path (Split-Path -Parent $target) -Force | Out-Null
    Copy-Item -LiteralPath $dll -Destination $target
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash -ne $patched) {
        throw "Payload hash mismatch: $target"
    }
    "$($paths[$i]) $($originalHashes[$i]) $patched"
}
New-Item -ItemType Directory -Path "$package/support" | Out-Null
$manifest | Set-Content -LiteralPath "$package/support/hashes.txt" -Encoding ascii
Copy-Item -LiteralPath "$template/support/files.bat" -Destination "$package/support/files.bat"
Copy-Item -LiteralPath "$template/卸载探针.bat" -Destination "$package/uninstall.bat"
$installer = Get-Content -Raw -LiteralPath "$template/install.bat" -Encoding ascii
$probeHash = '4DE54E51A472CB56931AAC1EAF3A82FFC14B899669EFDA2B790696EAA6C75B22'
if (!$installer.Contains($probeHash) -or !$installer.Contains($original.bundledSha256) -or
        $original.bundledSha256 -ne $original.installedSha256) {
    throw 'Package install template does not match the two original DLLs.'
}
$installer.Replace($probeHash, $patched) | Set-Content -LiteralPath "$package/install.bat" -Encoding ascii -NoNewline
@"
HellForge Editor $($baseline.editor.version) 简体中文 F8 验收包
适用于 Windows HellForge $($baseline.hellforge.version)（$($baseline.hellforge.commit)），游戏构建 $($baseline.hellforge.gameBuild)。

解压整个压缩包，关闭游戏和启动器。把包含 app 与 mods 的 HellForge 安装文件夹拖到 install.bat 上。
脚本先备份两份原版 Editor DLL，再替换为汉化版本。看到 Install OK 后，使用原启动器进游戏并按 F8。

查看装备、敌人与实体、生成、效果与高级。可用中文搜索异界尖塔核心、生命包架、酸液飞溅。
生成组合中的长成员列表可用鼠标悬停或键盘选中分组查看。请记录页面、对象和操作步骤，便于集中核对。

恢复原版时关闭游戏和启动器，把同一个安装文件夹拖到 uninstall.bat 上。
看到 Restore OK 后两份原版 DLL 已恢复。请保留本包中的 backup 文件夹；校验失败时先核对版本。
"@ | Set-Content -LiteralPath "$package/使用说明.txt" -Encoding utf8BOM

Compress-Archive -LiteralPath $package -DestinationPath $archive
Get-FileHash -LiteralPath $archive -Algorithm SHA256
