# AI Pipeline – Script Map

This document describes the **internal code structure** of the AI Pipeline system.

It helps developers understand:

* where processing logic lives
* how modules interact
* where new functionality can be added

---

# 1. Main System Components

The system consists of two primary runtime components.

## GUI Controller

```text
pipeline_gui.py
```

Responsibilities:

* user configuration
* language selection
* translation engine selection
* DeepL API key configuration
* pipeline start
* GUI parameter storage

The GUI writes configuration to:

```text
pipeline_settings.json
```

which is read by the processing pipeline.

---

## Main Processing Engine

```text
main_pipeline.py
```

This is the **core processing engine**.

Responsibilities:

* file detection
* task orchestration
* processing flow control
* calling ASR modules
* calling translation modules
* calling refinement modules
* final output handling

---

# 2. Configuration System

Configuration is distributed across several sources.

## Environment configuration

```text
.env
```

Contains system-level parameters:

Examples:

```
DEFAULT_LANG=en2hu
DEFAULT_TRANSLATOR=marian
ASR_QUALITY=medium
USE_REFINER=1
REFINER_MODEL=gemma2:9b
```

---

## Static Python configuration

```text
config.py
```

Defines:

* directory paths
* logging configuration
* watcher settings
* default translator

Example:

```
WATCH_DIR
DOCS_DIR
VIDEOS_DIR
UNKNOWN_DIR
FILE_STABLE_TIME
POLL_INTERVAL
```

---

## GUI configuration

```text
pipeline_settings.json
```

Stores runtime GUI settings:

Examples:

```
src_lang
tgt_lang
engine
cpu_threads
domain
use_gemma
```

---

# 3. File Router

Module:

```text
file_router/meta.py
```

Purpose:

Parse metadata embedded in filenames.

Example filename:

```
movie_en_hu_marian_c2.mp4
```

Metadata fields extracted:

```
source language
target language
translation engine
optional parameters
```

Although GUI configuration now handles most parameters, this system remains supported.

---

# 4. Watcher System

Class:

```
SimpleWatcher
```

Located in:

```
main_pipeline.py
```

Responsibilities:

* monitor the `watch-dir`
* detect new files
* ensure file stability
* move files to working directory
* launch appropriate processing pipeline

Key functions:

```
detect_category()
wait_for_file_stable()
make_work_subdir()
```

---

# 5. Media Processing Modules

Media files are processed through multiple stages.

## Audio extraction

Tool:

```
FFmpeg
```

Generated file:

```
movie_audio.wav
```

---

## Speech Recognition

Module:

```
asr.pipeline
```

Key function:

```
generate_subtitles()
```

Uses:

```
faster-whisper
```

Outputs:

```
movie_asr_en.srt
```

---

# 6. Translation System

Translation logic lives in:

```
translators/
```

Core components:

```
TranslationConfig
get_translator()
```

Supported engines:

```
MarianMT
M2M100
DeepL API
```

Subtitle translation:

```
subtitles/translate_subtitle.py
```

Key function:

```
translate_srt_file()
```

---

# 7. Chunking System

Module:

```
chunking/document_chunker.py
```

Function:

```
split_into_chunks_v3()
```

Purpose:

Split large documents into manageable translation blocks.

Chunk size dynamically determined by:

```
system/load_manager.py
```

Function:

```
compute_chunk_size()
```

---

# 8. Dictionary System

Module:

```
dictionary_replacer.py
```

Purpose:

Apply domain-specific terminology replacements.

Dictionary location:

```
dictionaries/
```

Example:

```
dict_medical_en_hu.json
```

Structure:

```
instructions
replacements
```

---

# 9. AI Refiner

Module inside:

```
main_pipeline.py
```

Function:

```
gemma_correction_module()
```

Uses:

```
Ollama
```

Typical model:

```
gemma2:9b
```

Responsibilities:

* improve translation style
* correct grammar
* enforce dictionary terminology

Prompt templates:

```
dictionaries/prompt_video.txt
dictionaries/prompt_doc.txt
```

---

# 10. Subtitle Postprocessing

Module:

```
subtitles/human_comfort.py
```

Function:

```
apply_human_comfort()
```

Purpose:

Improve subtitle readability.

Adjustments include:

* line length
* timing
* subtitle segmentation

Output audit file:

```
human_comfort_audit.txt
```

---

# 11. Output Finalization

Function:

```
finalize_and_move()
```

Responsibilities:

* create completion marker
* move output files to NAS or archive
* clean working directory

Completion marker:

```
.done
```

Output destination defined in:

```
.env
```

Example:

```
UTO_FELDOGOZO=C:\
```

---

# 12. Installer System

Installer location:

```
pythonini/AI_INSTALL.py
```

Responsibilities:

* create folder structure
* unpack models
* install Python dependencies
* generate `.env`
* create desktop shortcut
* configure system PATH

Installer is typically started via:

```
setup.bat
```

---

# 13. Release System

Release tools are located in:

```
pythonini/
```

Key scripts:

```
publish_release.py
make_install_zips.py
```

Batch launchers:

```
publish.bat
start_make_install_zips.bat
```

These scripts:

* package Python code
* package models
* generate installation ZIP archives

---

# 14. Development Workflow

Development is separated from production.

Production environment:

```
python/
```

Development environment:

```
pythonnew/
```

Typical workflow:

```
python
   ↓
copy to pythonnew
   ↓
develop & test
   ↓
publish_release
   ↓
new production version
```

This prevents production pipeline disruption during development.

---

# End of Document
