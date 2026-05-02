# Hozzájárulás az AI Offline Media Processing Pipeline projekthez

Köszönjük, hogy segíteni szeretnél! Az alábbi irányelvek segítenek a fejlesztésben való részvételben.

## Fejlesztői környezet beállítása

1. Klónozd a repository-t:
   ```bash
   git clone https://github.com/<felhasználónév>/<repo>.git
Hozd létre a fejlesztői környezetet a python mappa pythonnew-ként másolásával.

Telepítsd a szükséges Python csomagokat (a virtuális környezetedbe):

bash
pip install -r requirements.txt
Győződj meg róla, hogy az FFmpeg és az Ollama elérhetőek a rendszereden.

Fejlesztési folyamat
A fejlesztés a pythonnew mappában történik, így az éles környezet (python) érintetlen marad.

A GUI a START_AI.bat-tal indítható a fejlesztői könyvtárból, és egyértelműen jelzi a !!! FEJLESZTOI KORNYEZET (TEST LABOR) !!! feliratot.

Naplózás: a fejlesztői környezet saját log fájlt használ (pipeline_pythonnew.log).

Debugoláshoz használható a debug.bat, amely egy konzolt nyit a GUI mellett, és megjeleníti a Python Traceback-et, ha a GUI összeomlik.

Változtatások beküldése
Hozz létre egy új branchet a változtatásaidhoz:

bash
git checkout -b feature/rovid-leiras
Végezd el a módosításokat, és teszteld alaposan a pythonnew környezetben.

Commitold a változtatásokat egyértelmű commit üzenettel.

Pushold a branchet és nyiss Pull Request-et a main ágra.

Kérjük, kövesd a meglévő kódstílust, és ha lehetséges, mellékelj rövid leírást a változtatásokról.

Verzió kiadás
Amikor a fejlesztések stabil állapotba kerülnek, a publish.bat futtatásával kiadhatók, ami archiválja az éles kódot és telepíti a fejlesztői változatot.

Kérdésekkel nyugodtan nyiss egy issue-t.