@echo off
setlocal DisableDelayedExpansion
if "%~1"=="" goto usage
set "TARGET=%~f1"
set "BACKUP=%~dp0backup"
set "PAYLOAD=%~dp0payload"
if not exist "%PAYLOAD%\app\" set "PAYLOAD=%~dp0."

if not exist "%TARGET%\app\app-build.json" goto usage
call :files check || goto failed
call :files save || goto failed
call :files install || goto install_failed
echo Install OK.
goto done

:install_failed
call :files restore || goto failed
echo Installation interrupted. Both original Editor DLLs are in place.
goto failed

:files
call :%~1 app\bundled-mods\hellforge-editor\hellforge_editor.dll 73989B7828219A86E8C562247C78DCD56AA1C3077D284C825A9F221429221FB3 4DE54E51A472CB56931AAC1EAF3A82FFC14B899669EFDA2B790696EAA6C75B22 || exit /b 1
call :%~1 mods\hellforge-editor\hellforge_editor.dll 73989B7828219A86E8C562247C78DCD56AA1C3077D284C825A9F221429221FB3 4DE54E51A472CB56931AAC1EAF3A82FFC14B899669EFDA2B790696EAA6C75B22 || exit /b 1
exit /b 0

:check
set "FILE=%TARGET%\%~1"
call :verify %~2 %~3 || exit /b 1
set "CURRENT=%HASH%"
set "FILE=%PAYLOAD%\%~1"
call :verify %~3 || exit /b 1
if /i "%CURRENT%"=="%~2" if not exist "%BACKUP%\%~1" exit /b 0
set "FILE=%BACKUP%\%~1"
call :verify %~2
exit /b

:save
set "DST=%BACKUP%\%~1"
for %%F in ("%DST%") do if not exist "%%~dpF" md "%%~dpF"
if exist "%DST%" (
    set "FILE=%DST%"
    call :verify %~2
    exit /b
)
set "SRC=%TARGET%\%~1"
call :put %~2 /-y
exit /b

:install
set "SRC=%PAYLOAD%\%~1"
set "WANTED=%~3"
goto apply

:restore
set "SRC=%BACKUP%\%~1"
set "WANTED=%~2"

:apply
set "DST=%TARGET%\%~1"
set "FILE=%DST%"
call :verify %~2 %~3 || exit /b 1
if /i "%HASH%"=="%WANTED%" exit /b 0
call :put %WANTED% /y
exit /b

:put
set "TMPFILE=%DST%.hfzh-%RANDOM%-%RANDOM%.tmp"
if exist "%TMPFILE%" exit /b 1
copy /b "%SRC%" "%TMPFILE%" >nul || goto write_failed
set "FILE=%TMPFILE%"
call :verify %~1 || goto write_failed
move %~2 "%TMPFILE%" "%DST%" <nul >nul || goto write_failed
set "FILE=%DST%"
call :verify %~1
exit /b

:verify
set "HASH="
for /f "skip=1 delims=" %%H in ('%SystemRoot%\System32\certutil.exe -hashfile "%FILE%" SHA256 2^>nul') do if not defined HASH set "HASH=%%H"
if /i "%HASH%"=="%~1" exit /b 0
if not "%~2"=="" if /i "%HASH%"=="%~2" exit /b 0
echo File missing, unreadable, or SHA-256 mismatch: "%FILE%"
exit /b 1

:write_failed
if exist "%TMPFILE%" del /q "%TMPFILE%" >nul
echo Could not write "%DST%"
exit /b 1

:usage
echo Close HellForge and drag its installation folder onto this BAT.
goto failed

:failed
echo Stopped. Keep the backup and check the message above.
pause
exit /b 1

:done
pause
exit /b 0