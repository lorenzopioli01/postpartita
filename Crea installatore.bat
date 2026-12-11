@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title PostPartita - crea l'installatore da mandare agli amici
echo.
echo   PostPartita - creo l'installatore da mandare agli amici
echo   -------------------------------------------------------
echo.

rem --- 1. build the app (same as "Crea o aggiorna app.bat", without opening it)
call "%~dp0Crea o aggiorna app.bat" nolaunch
if errorlevel 1 goto :fail
if not exist "dist\PostPartita\PostPartita.exe" goto :fail

rem --- 2. Inno Setup, the free program that makes Windows installers
call :findiscc
if defined ISCC goto :have_iscc
echo.
echo   Primo uso: installo Inno Setup (gratuito, serve solo a creare l'installatore)...
winget install --id JRSoftware.InnoSetup -e --scope user --silent --accept-package-agreements --accept-source-agreements
call :findiscc
if defined ISCC goto :have_iscc
winget install --id JRSoftware.InnoSetup -e --silent --accept-package-agreements --accept-source-agreements
call :findiscc
if defined ISCC goto :have_iscc
echo.
echo   Non riesco a installare Inno Setup da solo.
echo   Scaricalo da https://jrsoftware.org/isdl.php , installalo e rilancia questo file.
pause
exit /b 1

:have_iscc
rem --- 3. version number from the program itself
"%CD%\.build-venv\Scripts\python.exe" -c "import postpartita; print(postpartita.__version__)" > "%TEMP%\pp_version.txt"
set /p VER=<"%TEMP%\pp_version.txt"
if not defined VER set "VER=0.0.0"

echo   Creo l'installatore (qualche minuto: comprime circa 120 MB)...
"%ISCC%" /Q "/DAppVersion=%VER%" "/DRoot=%CD%" "%CD%\installer\postpartita.iss"
if not exist "dist\PostPartita-Setup-%VER%.exe" goto :fail

echo.
echo   Fatto! L'installatore e' qui:
echo   %CD%\dist\PostPartita-Setup-%VER%.exe
echo.
echo   Mandalo al tuo amico (WeTransfer, Google Drive...). Lui fa doppio clic e segue i passaggi.
explorer /select,"%CD%\dist\PostPartita-Setup-%VER%.exe"
pause
exit /b 0

:findiscc
set "ISCC="
for %%p in ("%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" "%ProgramFiles%\Inno Setup 6\ISCC.exe") do if exist %%p set "ISCC=%%~p"
exit /b 0

:fail
echo.
echo   Qualcosa non ha funzionato: copia le righe qui sopra e mandamele.
pause
exit /b 1
