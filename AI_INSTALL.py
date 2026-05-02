# AI_INSTALL.py

import os
import zipfile
import subprocess
import sys
from pathlib import Path

def log(msg):
    print(f"[INSTALLER] {msg}")

def run_setup():
    BASE_DIR = Path(__file__).resolve().parent.parent
    INI_DIR = Path(__file__).resolve().parent
    
    log(f"Telepites helye: {BASE_DIR}")

    # 1. Mappak letrehozasa
    folders = [
        "python", "models_asr", "models_translation", 
        "data-new/watch-dir", "data-new/work-dir/videos", "data-new/work-dir/docs", "data-new/work-dir/unknown"
    ]
    for folder in folders:
        (BASE_DIR / folder).mkdir(parents=True, exist_ok=True)

    # 2. ZIP Kibontas a pythonini mapparol a BASE_DIR-be
    zip_map = {
        "PYTHON_CODE.zip": "python",
        "AI_MODELS_ASR.zip": "models_asr",
        "AI_MODELS_TRANSLATION.zip": "models_translation"
    }
    for zname, target in zip_map.items():
        zpath = INI_DIR / zname
        if zpath.exists():
            log(f"Kibontas: {zname} -> {target}...")
            with zipfile.ZipFile(zpath, 'r') as zref:
                zref.extractall(BASE_DIR / target)

    # 3. .env Generalas az uj strukturahoz merve
    log(".env fajl letrehozasa...")
    clean_base = str(BASE_DIR).replace('\\', '/')
    
    env_content = f"""# --- RENDSZER ---
BASE_DIR={clean_base}
LOG_LEVEL=INFO

# --- FORDÍTÁS ---
DEFAULT_LANG=en2hu
DEFAULT_TRANSLATOR=marian
CHUNK_SIZE=300
HU_POSTPROCESS=1

# --- DEEPL (Opcionális - API kulcs szükséges) ---
USE_DEEPL=1
DEEPL_API_KEY=
DEEPL_API_URL=https://api-free.deepl.com/v2/translate

# ============================================================
# FASTER-WHISPER (ASR) BEÁLLÍTÁSOK (CPU OPTIMALIZÁLT)
# ============================================================
WHISPER_DEVICE=cpu
WHISPER_COMPUTE_TYPE=float32
ASR_QUALITY=medium
ASR_VAD=off
ASR_VAD_MIN_SILENCE_MS=350
ASR_BEAM_SIZE=3
NEW_SENTENCE_GAP=1.2

# ------------------------------------------------------------
# SPECIÁLIS RECEPTJEID (Jegyzethez)
# ------------------------------------------------------------
# 0. "Default": ASR_VAD=off | ASR_BEAM_SIZE=5 | ASR_VAD_MIN_SILENCE_MS=350
# 1. "IS ISMÉTLÉS ELLEN": ASR_VAD=on | ASR_BEAM_SIZE=7
# 2. "HA TÚL SOKAT HAGY KI": ASR_VAD=off | ASR_BEAM_SIZE=3
# 3. "ZAJOS VIDEÓ": ASR_VAD=on | ASR_VAD_MIN_SILENCE_MS=500
# ------------------------------------------------------------
# Faster-Whisper Gyorssegéd (Összegzés)
# Probléma         Megoldás a .env-ben   Hatás
# ------------------------------------------------------------------------
# Ismételgetés     ASR_VAD=on            Az AI nem próbál beszédet hallani a csendbe.
# Pontatlanság     ASR_QUALITY=large-v2  Okosabb, de lassabb modell használata.
# Kihagyott szavak ASR_BEAM_SIZE=10      Alaposabb keresés a lehetséges szavak között.
# Összefolyó szöv. NEW_SENTENCE_GAP=1.0  Gyakoribb és rövidebb feliratblokkok.
# ============================================================

# ============================================================
# UTÓ FELDOLGOZÁS KÖNYVTÁR A NAS-ON
# ============================================================
UTO_FELDOGOZO=C:\

# ============================================================
# OLLAMA / REFINER (Stílusjavító)
# ============================================================
USE_REFINER=1
REFINER_HOST=http://localhost:11434
REFINER_MODEL=gemma2:9b
REFINER_TEMPERATURE=0.0
REFINER_TIMEOUT=900
"""
    with open(BASE_DIR / ".env", "w", encoding="utf-8") as f:
        f.write(env_content)

    # 4. Virtualis kornyezet (venv) es fuggosegek
    log("Venv es csomagok telepitese (ez eltarthat egy darabig)...")
    venv_dir = BASE_DIR / "venv"
    if not venv_dir.exists():
        subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True)
    
    pip = venv_dir / "Scripts" / "pip.exe" if os.name=="nt" else venv_dir / "bin" / "pip"
    req = BASE_DIR / "python" / "requirements.txt"
    if req.exists():
        subprocess.run([str(pip), "install", "-r", str(req)], check=True)

    # 5. Parancsikon letrehozasa Powershell segitsegevel
    try:
        log("Parancsikon letrehozasa az asztalon...")
        import winreg
        try:
            reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders")
            desktop_path, _ = winreg.QueryValueEx(reg_key, "Desktop")
            desktop = os.path.expandvars(desktop_path)
            winreg.CloseKey(reg_key)
        except Exception:
            desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
        
        shortcut_path = os.path.join(desktop, "AI Pipeline.lnk")
        target_path = str(BASE_DIR / "python" / "START_AI.bat") 
        working_dir = str(BASE_DIR / "python")
        
        ps_command = (
            f"$wshell = New-Object -ComObject WScript.Shell; "
            f"$shortcut = $wshell.CreateShortcut('{shortcut_path}'); "
            f"$shortcut.TargetPath = '{target_path}'; "
            f"$shortcut.WorkingDirectory = '{working_dir}'; "
            f"$shortcut.Save()"
        )
        
        subprocess.run(["powershell", "-NoProfile", "-Command", ps_command], check=True)
        log(f"Parancsikon letrehozva itt: {desktop}")
    except Exception as e:
        log(f"Parancsikon hiba (manualis inditas szukseges): {e}")
        
        
    # 6. Rendszer PATH beallitasa (Tiszta Python winreg modszer - Nincs PowerShell fuggoseg!)
    log("BASE_DIR hozzaadasa a felhasznaloi PATH-hoz...")
    try:
        import winreg
        # Megnyitjuk a Registry-t ott, ahol a felhasználói környezeti változók vannak
        reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment", 0, winreg.KEY_ALL_ACCESS)
        
        try:
            current_path, _ = winreg.QueryValueEx(reg_key, "PATH")
        except FileNotFoundError:
            current_path = "" # Ha még sosem volt egyedi PATH beállítva a felhasználónak
            
        clean_base_win = str(BASE_DIR).replace('/', '\\')
        
        # Csak akkor irjuk be, ha meg nincs ott
        if clean_base_win not in current_path:
            new_path = f"{current_path};{clean_base_win}" if current_path else clean_base_win
            # Visszaírjuk a Registry-be
            winreg.SetValueEx(reg_key, "PATH", 0, winreg.REG_EXPAND_SZ, new_path)
            log("PATH sikeresen frissitve a Registry-ben! (Uj parancssor/gep ujrainditas szukseges)")
        else:
            log("A BASE_DIR mar szerepel a PATH-ban, nem szukseges modositani.")
            
        winreg.CloseKey(reg_key)
        
        # Szólunk a Windowsnak, hogy frissült a környezet (hogy ne kelljen mindig újraindítani a gépet)
        import ctypes
        HWND_BROADCAST = 0xFFFF
        WM_SETTINGCHANGE = 0x001A
        ctypes.windll.user32.SendMessageTimeoutW(HWND_BROADCAST, WM_SETTINGCHANGE, 0, "Environment", 0, 1000, None)
        
    except Exception as e:
        log(f"PATH beallitasa sikertelen (manualisan kell hozzaadni): {e}")

if __name__ == "__main__":
    run_setup()