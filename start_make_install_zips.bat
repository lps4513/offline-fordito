@echo off
title AI Telepito elokeszites
cd /d "%~dp0"
echo Python ellenorzese...
python --version >nul 2>&1
if errorlevel 1 (
    echo HIBA: Python nincs telepitve vagy nincs a PATH-ban!
    pause
    exit /b
)

echo ZIP file generalo inditasa...
python make_install_zips.py
pause
