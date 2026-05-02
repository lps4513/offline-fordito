# AI Pipeline – Internal Processing Flow

This document describes how the **AI Processing Pipeline** executes tasks internally.

It is intended for **developers who want to understand or extend the system**.

---

# 1. System Entry Point

The system is typically started through:

```
START_AI.bat
```

or

```
START_AI_new.bat
```

These scripts start the two main components:

```
pipeline_gui.py
main_pipeline.py
```

Architecture:

```
User
 │
 ▼
GUI (pipeline_gui.py)
 │
 ▼
Main Pipeline Controller (main_pipeline.py)
```

The GUI handles:

* user configuration
* language selection
* translation engine selection
* DeepL API configuration
* pipeline start

The actual processing is executed by:

```
main_pipeline.py
```

---

# 2. Pipeline High Level Flow

```
INPUT FILE
   │
   ▼
WATCH DIRECTORY
   │
   ▼
FILE DETECTION
   │
   ▼
PREPROCESSING
   │
   ├──────────── MEDIA PIPELINE
   │
   └──────────── DOCUMENT PIPELINE
```

The pipeline automatically detects the file type.

---

# 3. Supported Input Types

## Media

```
mp4
mkv
mov
wav
```

## Subtitle

```
srt
```

## Documents

```
docx
txt
pdf
```

---

# 4. Work Directory Creation

When processing begins the system moves the file from:

```
data/watch-dir
```

to:

```
data/work-dir/(videos or docs)<filename_metadata>
```

Example:

```
LoveatFirst_en2hu.mp4
```

Creates:

```
data/work-dir/videos/LoveatFirst_en2hu_mp4
```

This directory contains all intermediate processing files.

---

# 5. Media Processing Pipeline

Media files follow this path:

```
Video/Audio
   │
   ▼
FFmpeg Audio Extraction
   │
   ▼
Speech Recognition (ASR)
   │
   ▼
Translation Engine
   │
   ▼
Optional AI Refiner (Ollama)
   │
   ▼
Postprocessing
   │
   ▼
Output
```

### Step 1 – Audio Extraction

Video files are converted to audio using:

```
FFmpeg
```

Generated file:

```
movie_audio.wav
```

---

### Step 2 – Speech Recognition

Speech recognition uses:

```
faster-whisper
```

Models available:

```
small
medium
large-v2
```

Output:

```
movie_asr_en.srt
```

---

### Step 3 – Translation

The ASR output is translated using one of the following engines:

```
MarianMT
M2M100
DeepL (optional online API)
```

Generated file:

```
movie_translated_hu.srt
```

---

### Step 4 – AI Refiner (Optional)

Optional refinement uses:

```
Ollama
```

Example model:

```
gemma2:9b
```

The refiner improves:

* grammar
* sentence structure
* readability

Output:

```
movie_post_translated_hu.srt
```

---

# 6. Document Processing Pipeline

Document files are processed differently.

```
Document Input
   │
   ▼
Text Extraction
   │
   ▼
Text Normalization
   │
   ▼
Translation Engine
   │
   ▼
Optional AI Refiner
   │
   ▼
Postprocessing
   │
   ▼
Output
```

Supported formats:

```
docx
pdf
txt
```

All formats are converted internally to:

```
txt
```

---

# 7. Chunk Processing

Large texts are split into manageable segments.

Example files:

```
origchunk_srt_0001.txt
origchunk_srt_0002.txt
origchunk_srt_0003.txt
```

Translated versions:

```
transchunk_srt_0001.txt
transchunk_srt_0002.txt
transchunk_srt_0003.txt
```

Chunking improves:

* translation stability
* memory usage
* processing speed

---

# 8. Final Work Directory Example

Example structure after processing:

```
LoveatFirst_en2hu_mp4
│
│   .done
│   human_comfort_audit.txt
│   LoveatFirst_en2hu.mp4
│   LoveatFirst_en2hu_audio.wav
│   LoveatFirst_en2hu_asr_en.srt
│   LoveatFirst_en2hu_translated_hu.srt
│   LoveatFirst_en2hu_post_translated_hu.srt
│
└── chunks
    │
    ├── origchunk_srt_0001.txt
    ├── origchunk_srt_0002.txt
    ├── origchunk_srt_0003.txt
    │
    ├── transchunk_srt_0001.txt
    ├── transchunk_srt_0002.txt
    └── transchunk_srt_0003.txt
```

---

# 9. Completion Marker

When processing finishes the system creates:

```
.done
```

This file indicates that the pipeline finished successfully.

It allows:

* automated monitoring
* NAS post-processing
* batch automation

---

# 10. Output Handling

Final output files are copied to a directory defined in:

```
.env
```

Example:

```
UTO_FELDOGOZO=C:\
```

This prevents the working directory from growing indefinitely.

---

# 11. Offline Architecture

The pipeline is designed to run **fully offline**.

Local components include:

```
faster-whisper
MarianMT
M2M100
Ollama
```

Optional online component:

```
DeepL API
```

---

# 12. Development Mode

Development is performed in:

```
pythonnew
```

Production code runs from:

```
python
```

Workflow:

```
python → copy → pythonnew → develop → publish → python
```

This prevents breaking the production pipeline.

---

# 13. Versioning

The system maintains automatic backups.

Example:

```
python_backup_v4.4_b1_20260227_230954.zip
```

Version structure:

```
version_build_timestamp
```

This allows rollback to previous pipeline versions.

---

# 14. Release Publishing

New versions are published using:

```
publish.bat
```

Which runs:

```
publish_release.py
```

This prepares the system for distribution and deployment.

---

# End of Document
