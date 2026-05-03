# AI Offline Translator Pipeline

Offline AI rendszer dokumentumok és videó feliratok fordítására.

## Mi ez?

Ez egy telepíthető rendszer, amely:

- dokumentumokat fordít (txt, pdf, docx)
- videókhoz feliratot készít és fordít
- offline működésre optimalizált
- több fordító modellt támogat (Marian, M2M100, DeepL)

A teljes rendszer a telepítés során épül fel.

---

## Gyors indítás (Quick Start)

1. Töltsd le a repository-t
2. Futtasd:


setup.bat


3. Kövesd az utasításokat

A telepítés után a rendszer automatikusan:
- létrehozza a könyvtárstruktúrát
- telepíti a szükséges Python környezetet
- letölti a szükséges modelleket

---

## Hogyan működik?

A rendszer file-alapú:


watch-dir -> work-dir -> output


1. bemeneti file bemásolása a watch mappába
2. automatikus feldolgozás
3. eredmény a work mappában

---

## Támogatott formátumok

Dokumentum:
- txt
- pdf
- docx

Videó:
- mp4
- mkv
- avi
- mov
- srt

---

## Fordító motorok

- MarianMT (offline)
- M2M100 (offline)
- DeepL (online, opcionális)

---

## Fontos megjegyzés

A repository NEM tartalmaz minden modellt.

A modellek:
- telepítéskor töltődnek le
- vagy helyben kerülnek használatra

Ez csökkenti a repository méretét.

---

## Projekt struktúra (telepítés után)


AI_HOME/
├── python/
├── pythonnew/
├── models_asr/
├── models_translation/
├── data/


---

## License

MIT