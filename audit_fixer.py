# audit_fixer.py

import os
import re
import math
import subprocess

def time_to_ms(time_str):
    h, m, s_ms = time_str.split(':')
    s, ms = s_ms.split(',')
    return int(h) * 3600000 + int(m) * 60000 + int(s) * 1000 + int(ms)

def ms_to_time(ms):
    ms = max(0, int(ms))
    h = math.floor(ms / 3600000)
    ms %= 3600000
    m = math.floor(ms / 60000)
    ms %= 60000
    s = math.floor(ms / 1000)
    ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def play_snippet(media_path, start_ms):
    """Lejátszik egy 12 másodperces részletet az ffplay segítségével (2 mp-vel a felirat előtt kezdve)"""
    start_sec = max(0, (start_ms / 1000.0) - 2.0)
    duration_sec = 14.0 # 14 másodpercnyi ablak, hogy biztosan meghalljuk a csúszást
    
    print(f"\n[FFPLAY] Lejátszás indítása: {start_sec:.1f} mp-től (14 másodperces ablak)...")
    
    # -nodisp: Nem nyit videóablakot, csak a hangot játssza le, így gyorsabb!
    # -autoexit: Leáll, amint lejárt a 14 másodperc
    cmd = ['ffplay', '-nodisp', '-autoexit', '-ss', str(start_sec), '-t', str(duration_sec), media_path]
    
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        print("\n[HIBA] Nem talalom az 'ffplay' programot! Biztosan telepitve van az FFmpeg es benne van a PATH-ban?")

def run_fixer():
    print("="*60)
    print("HUMAN COMFORT - INTERAKTIV AUDIT JAVITO")
    print("="*60)
    
    folder_path = input("Kerlek, masold be a mappa utvonalat (pl. Q:\\...\\LoveatFirst_en2hu_mp4):\n> ").strip().strip('"')
    
    if not os.path.exists(folder_path):
        print("Nem talalhato a mappa!")
        return

    # Fájlok megkeresése a mappában
    audit_file, srt_file, media_file = None, None, None
    for f in os.listdir(folder_path):
        if f == "human_comfort_audit.txt":
            audit_file = os.path.join(folder_path, f)
        elif f.endswith(".srt") and "post_translated" in f:
            srt_file = os.path.join(folder_path, f)
        elif f.endswith(".srt") and "translated" in f and not srt_file:
            srt_file = os.path.join(folder_path, f)
        elif f.lower().endswith(('.mp4', '.mkv', '.avi', '.wav', '.mp3')):
            media_file = os.path.join(folder_path, f)

    if not audit_file or not srt_file or not media_file:
        print(f"Hianyzo fajlok! Audit: {bool(audit_file)}, SRT: {bool(srt_file)}, Media: {bool(media_file)}")
        return

    # Audit log beolvasása és ID-k kinyerése
    flagged_ids = []
    with open(audit_file, 'r', encoding='utf-8') as f:
        content = f.read()
        # Kikeressük az összes [Felirat: 123] részt
        matches = re.findall(r'\[Felirat: (\d+)\]', content)
        flagged_ids = [int(m) for m in matches]

    if not flagged_ids:
        print("Az audit naplo üres, nincs mit javitani!")
        return

    print(f"\n{len(flagged_ids)} gyanus feliratot talaltam. Kezdjuk az ellenorzest!")

    # SRT beolvasása blokkokra
    with open(srt_file, 'r', encoding='utf-8') as f:
        blocks = f.read().strip().split('\n\n')

    modified = False

    for block_idx, block in enumerate(blocks):
        lines = block.strip().split('\n')
        if len(lines) < 3: continue
        
        sub_id = int(lines[0])
        if sub_id in flagged_ids:
            time_line = lines[1]
            text = "\n".join(lines[2:])
            match = re.match(r'(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})', time_line)
            
            if match:
                start_ms = time_to_ms(match.group(1))
                end_ms = time_to_ms(match.group(2))
                duration = end_ms - start_ms

                print("-" * 60)
                print(f"{sub_id}. FELIRAT | Eredeti ido: {time_line}")
                print(f"Szoveg: {text.replace(chr(10), ' ')}")
                
                while True:
                    # Lejátszás (Itt hívjuk Samet!)
                    play_snippet(media_file, start_ms)
                    
                    print("\nHova igazitsuk a feliratot?")
                    print("  [E] Elejere (+0 mp) - Azonnal kezdodik")
                    print("  [K] Kozepere (+4 mp) - Kesleltetve")
                    print("  [V] Vegere (+8 mp) - Nagyon kesleltetve")
                    print("  [U] Ujra lejatszas (Jatszd ujra, Sam!)")
                    print("  [X] Kihagyas (Jo ez igy, ne bantsd)")
                    
                    valasz = input("Valasz (E/K/V/U/X): ").strip().upper()
                    
                    if valasz == 'U':
                        print("\nSam ujra jatszik...")
                        continue # Visszaugrik a ciklus elejére, újra lejátsza!
                    elif valasz == 'X':
                        print("Kihagyva.")
                        break
                    elif valasz in ['E', 'K', 'V']:
                        shift_ms = 0
                        if valasz == 'K': shift_ms = 4000
                        if valasz == 'V': shift_ms = 8000
                        
                        uj_start = start_ms + shift_ms
                        uj_end = uj_start + duration
                        
                        lines[1] = f"{ms_to_time(uj_start)} --> {ms_to_time(uj_end)}"
                        blocks[block_idx] = "\n".join(lines)
                        modified = True
                        print(f"Javitva! Uj ido: {lines[1]}")
                        break
                    else:
                        print("Ervenytelen valasz!")

    # Ha volt módosítás, mentsük felül az SRT-t
    if modified:
        with open(srt_file, 'w', encoding='utf-8') as f:
            f.write("\n\n".join(blocks) + "\n\n")
        print("\nKESZ! Az SRT fajl sikeresen frissitve a NAS-on.")
    else:
        print("\nNem tortent modositas.")

if __name__ == "__main__":
    run_fixer()
    input("\nNyomj Entert a kilepeshez...")