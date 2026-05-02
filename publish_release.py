# publish_release.py

import os
import shutil
import json
import traceback
from datetime import datetime
from pathlib import Path

def publish_release():
    # --- JAVÍTOTT ÚTVONALAK ---
    INI_DIR = Path(__file__).resolve().parent
    BASE_DIR = INI_DIR.parent
    DEV_DIR = BASE_DIR / "pythonnew"
    PROD_DIR = BASE_DIR / "python"

    print("="*50)
    print("AI PIPELINE AUTOMATA KIADASI RENDSZER")
    print("="*50)

    if not DEV_DIR.exists():
        print(f"[HIBA] A 'pythonnew' mappa nem talalhato itt: {DEV_DIR}")
        return

    version_file = DEV_DIR / "version.json"
    major, minor, build = 4, 0, 0
    
    if version_file.exists():
        try:
            with open(version_file, "r") as f:
                v_data = json.load(f)
                v_str = str(v_data.get("version", "4.0"))
                parts = v_str.split('.')
                major = int(parts[0]) if len(parts) > 0 else 4
                minor = int(parts[1]) if len(parts) > 1 else 0
                build = int(v_data.get("build", 0))
        except Exception as e: 
            print(f"[FIGYELMEZTETES] Verziofajl olvasasi hiba: {e}. Alapertekek hasznalata.")

    while True:
        print(f"\n--- Jelenlegi verzio a pythonnew-ban: v{major}.{minor} (Build {build}) ---")
        print("Mit szeretnel novelni?")
        print("  [F] Foverzio     (Pl. v5.0 Build 1)")
        print("  [M] Mellekverzio (Pl. v4.1 Build 1)")
        print("  [B] Csak Build   (Pl. v4.0 Build 2)")
        print("  [X] Kilepes      (Megse)")
        
        valasz = input("\nValasz (F/M/B/X): ").strip().upper()
        
        n_major, n_minor, n_build = major, minor, build
        
        if valasz == 'F':
            n_major += 1; n_minor = 0; n_build = 1
        elif valasz == 'M':
            n_minor += 1; n_build = 1
        elif valasz == 'B':
            n_build += 1
        elif valasz == 'X':
            print("Kilepes. Nem tortent modositas.")
            return
        else:
            print("Ervenytelen valasz!")
            continue
            
        print(f"\n>> Tervezett uj verzio: v{n_major}.{n_minor} (Build {n_build}) <<")
        
        release_notes = input("Mik az ujdonsagok ebben a verzioban? (Irj egy rovid osszefoglalot):\n> ").strip()
        if not release_notes:
            release_notes = "Hibajavitasok es belso finomhangolasok."

        megerosites = input("Biztosan elesited ezt a verziot? (I/N): ").strip().upper()
        
        if megerosites == 'I':
            major, minor, build = n_major, n_minor, n_build
            break
        else:
            print("Vissza a tervezeshez...\n")

    # Verzió mentése
    version_data = {"version": f"{major}.{minor}", "build": build}
    with open(version_file, "w") as f:
        json.dump(version_data, f, indent=4)
    print(f"\n[OK] Uj verzio elmentve a pythonnew mappaba.")

    # --- ZIP TÖMÖRÍTÉS ÉS VERZIÓ KIOLVASÁS ---
    if PROD_DIR.exists():
        # Megkeressük az éles mappa jelenlegi verzióját
        old_v_str = "v_ismeretlen"
        old_v_file = PROD_DIR / "version.json"
        if old_v_file.exists():
            try:
                with open(old_v_file, "r") as f:
                    old_d = json.load(f)
                    old_v_str = f"v{old_d.get('version', 'X')}_b{old_d.get('build', 'X')}"
            except:
                pass

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # A biztonsági mentések a gyökérkönyvtárba (C:\AI) kerülnek
        backup_name = f"python_backup_{old_v_str}_{timestamp}"
        backup_path = BASE_DIR / backup_name
        
        print(f"[MENTES] A regi 'python' mappa tomoritese (Ez eltarthat egy kis ideig): {backup_name}.zip ...")
        try:
            shutil.make_archive(str(backup_path), 'zip', str(PROD_DIR))
            print("[MENTES] Tomorites kesz! Regi kicsomagolt mappa torlese...")
            shutil.rmtree(str(PROD_DIR))
        except Exception as e:
            print(f"[HIBA] Nem sikerult a mentes/torles (Futo python program lehet a hatterben!): {e}")
            return

    # Élesítés
    print(f"[PUBLIKALAS] A 'pythonnew' masolasa 'python' neven...")
    shutil.copytree(str(DEV_DIR), str(PROD_DIR))
    
    # CHANGELOG MENTÉSE
    changelog_path = BASE_DIR / "CHANGELOG.txt"
    try:
        with open(changelog_path, "a", encoding="utf-8") as f:
            f.write(f"=== v{major}.{minor} (Build {build}) ===\n")
            f.write(f"Datum: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
            f.write(f"Valtozasok:\n- {release_notes}\n\n")
        print(f"[OK] CHANGELOG.txt frissitve.")
    except Exception as e:
        print(f"[FIGYELMEZTETES] Nem sikerult irni a CHANGELOG.txt-be: {e}")

    print("\nSIKERES KIADAS!")
    print(f"Az AI Pipeline v{major}.{minor} (Build {build}) elesitve lett.")

if __name__ == "__main__":
    try:
        publish_release()
    except Exception as e:
        print("\nVARATLAN HIBA:")
        traceback.print_exc()
    finally:
        input("\nNyomj Entert a kilepeshez...")