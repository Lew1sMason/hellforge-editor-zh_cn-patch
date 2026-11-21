@echo off
setlocal DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
start "" "%~dp0inspect-overlay.exe" "%~dp0hellforge_editor.dll" "%~dp0catalog" "%~dp0initial.bmp"
popd
