@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
title PostPartita - crea o aggiorna l'app desktop
echo.
echo   PostPartita - creo o aggiorno l'app desktop
echo   ------------------------------------------
echo   Le tue partite e analisi non vengono toccate.
echo.

rem --- 1. if the app is open, close it (its files are about to be replaced)
tasklist /FI "IMAGENAME eq PostPartita.exe" 2>nul | find /I "PostPartita.exe" >nul
if not errorlevel 1 (
  echo   Chiudo PostPartita, che era aperta...
  taskkill /IM PostPartita.exe /F >nul 2>&1
  timeout /t 2 /nobreak >nul
)

rem --- 2. a private Python environment just for building the app (created once)
if not exist ".build-venv\Scripts\python.exe" (
  echo   Primo avvio: preparo l'ambiente. Ci vuole qualche minuto, solo questa volta.
  py -3 -m venv .build-venv >nul 2>&1
  if not exist ".build-venv\Scripts\python.exe" python -m venv .build-venv
)
if not exist ".build-venv\Scripts\python.exe" (
  echo   ERRORE: non trovo Python. Installa Python 3 da python.org e riprova.
  pause
  exit /b 1
)
set "PY=%CD%\.build-venv\Scripts\python.exe"

echo   [1/4] Aggiorno gli strumenti...
"%PY%" -m pip install --quiet --disable-pip-version-check --upgrade pyinstaller pywebview
if errorlevel 1 goto :fail
echo   [2/4] Installo la versione attuale di PostPartita...
"%PY%" -m pip install --quiet --disable-pip-version-check .
"%PY%" -m pip install --quiet --disable-pip-version-check --force-reinstall --no-deps .
if errorlevel 1 goto :fail

rem --- 3. find Stockfish (the same one the app already uses)
set "SF="
"%PY%" -c "from postpartita import store; print(store.find_stockfish(store.load_config()) or '')" > "%TEMP%\pp_stockfish.txt" 2>nul
set /p SF=<"%TEMP%\pp_stockfish.txt"

echo   [3/4] Creo l'app (circa un minuto)...
"%PY%" -m PyInstaller --noconfirm --clean --log-level ERROR --windowed --name PostPartita ^
  --icon "%CD%\postpartita\icon.ico" --collect-data postpartita --collect-submodules postpartita ^
  --distpath "%CD%\dist" --workpath "%CD%\build\pyinstaller" --specpath "%CD%\build" "%CD%\app_desktop.py"
if not exist "dist\PostPartita\PostPartita.exe" goto :fail

if not defined SF goto :nosf
mkdir "dist\PostPartita\stockfish" >nul 2>&1
copy /y "%SF%" "dist\PostPartita\stockfish\stockfish.exe" >nul
echo         Stockfish incluso nell'app.
goto :shortcuts
:nosf
echo         Attenzione: Stockfish non trovato. Potrai indicarlo dalle Impostazioni dell'app.
:shortcuts

echo   [4/4] Collegamenti sul Desktop e nel menu Start...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$w=New-Object -ComObject WScript.Shell; foreach($d in @([Environment]::GetFolderPath('Desktop'),[Environment]::GetFolderPath('Programs'))){ $s=$w.CreateShortcut((Join-Path $d 'PostPartita.lnk')); $s.TargetPath='%CD%\dist\PostPartita\PostPartita.exe'; $s.WorkingDirectory='%CD%\dist\PostPartita'; $s.IconLocation='%CD%\dist\PostPartita\PostPartita.exe,0'; $s.Description='PostPartita - revisione delle tue partite'; $s.Save() }"

echo.
echo   Fatto! Apri PostPartita dall'icona sul Desktop.
echo   Quando ricevi aggiornamenti, rilancia questo file.
echo.
if /i "%~1"=="nolaunch" exit /b 0
start "" "dist\PostPartita\PostPartita.exe"
timeout /t 8 >nul
exit /b 0

:fail
echo.
echo   Qualcosa non ha funzionato: copia le righe qui sopra e mandamele.
if /i not "%~1"=="nolaunch" pause
exit /b 1
