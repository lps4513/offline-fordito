@echo off
title AI Pipeline Release Manager
cd /d "%~dp0"

echo Aktualis konyvtar: %CD%
echo Virtualis kornyezet aktivalasa...

call ..\venv\Scripts\activate
if errorlevel 1 (
    echo [HIBA] Nem talalhato a venv a gyokerkonyvtarban!
    pause
    exit /b
)

python publish_release.py
pause