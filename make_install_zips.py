#!/usr/bin/env python3
# make_install_zips.py

import zipfile
from pathlib import Path

INI_DIR = Path(__file__).resolve().parent
BASE_DIR = INI_DIR.parent 

ZIP_DEFINITIONS = [
    ("python", "PYTHON_CODE.zip"), # Szigorúan a stabil "python" mappát csomagolja!
    ("models_asr", "AI_MODELS_ASR.zip"),
    ("models_translation", "AI_MODELS_TRANSLATION.zip"),
]

# Kibővített kivételek: gui_state.json kizárva, hogy az ablakbeállítások ne vándoroljanak át
EXCLUDE = ["__pycache__", ".venv", "venv", ".env", ".git", "*.pyc", "pipeline.log", "logs", "gui_state.json"]

def zip_directory(source_dir: Path, zip_path: Path):
    if not source_dir.exists(): 
        print(f"FIGYELEM: A {source_dir} nem talalhato, kihagyva.")
        return
        
    print(f"Csomagolas: {zip_path.name}...")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in source_dir.rglob("*"):
            if any(p in str(file_path) for p in EXCLUDE): continue
            if file_path.is_file():
                arcname = file_path.relative_to(source_dir)
                zf.write(file_path, arcname)

if __name__ == "__main__":
    for d, z in ZIP_DEFINITIONS:
        zip_directory(BASE_DIR / d, INI_DIR / z)
    print("Kesz! A telepitocsomagok frissitve a pythonini mappaban.")