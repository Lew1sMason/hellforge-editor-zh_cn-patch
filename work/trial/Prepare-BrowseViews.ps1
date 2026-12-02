$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$repo = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$builder = 'work/build/editor-0.4.2'
$scratch = "$builder/views-source"
$gitOptions = @('-c', "safe.directory=$($repo.Replace('\', '/'))")

Push-Location -LiteralPath $repo
try {
    New-Item -ItemType Directory -Path $scratch -Force | Out-Null
    Copy-Item -LiteralPath "$builder/trial-source/native" -Destination $scratch -Recurse -Force
    python work/trial/prepare-browse-detail.py --views
    git @gitOptions apply --directory=$scratch work/trial/browse-views-detail.patch
    python work/trial/prepare-views.py
    git @gitOptions apply --directory=$scratch work/trial/views.patch
    python work/trial/prepare-equipment.py
    git @gitOptions apply --directory=$scratch work/trial/equipment.patch
    python work/trial/prepare-weapon-feedback.py
    python work/trial/prepare-equipment-names.py
    git @gitOptions apply --directory=$scratch work/trial/search-ime.patch
} finally {
    Pop-Location
}
