# AI Pipeline Architecture

This document explains the internal architecture of the **AI Processing Pipeline**.

The goal of the system is to provide a **fully offline media and document processing pipeline** capable of:

* speech recognition
* translation
* subtitle generation
* document translation
* optional AI refinement

The system is designed to work on **consumer hardware with CPU-only inference**.

---

# 1. System Overview

The pipeline processes different input types through a modular architecture.

```
INPUT
   │
   ▼
File Detection
   │
   ▼
Preprocessing
   │
   ▼
ASR (Speech Recognition)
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
OUTPUT
```

Each stage is implemented as a **separate processing step**, allowing the pipeline to skip unnecessary stages depending on the input type.

---

# 2. Entry Points

The system has two main entry points.

## GUI Launcher

```
START_AI.bat
```

This launches:

```
pipeline_gui.py
```

The GUI allows users to:

* configure translation settings
* choose translation engines
* start processing
* manage configuration parameters

The GUI is tightly integrated with the pipeline execution module.

---

## Processing Engine

```
main_pipeline.py
```

This module performs the actual processing tasks.

Responsibilities include:

* detecting file types
* orchestrating pipeline steps
* managing intermediate files
* controlling ASR and translation engines

---

# 3. Processing Workflow

## File Input

Files can enter the pipeline in two ways:

### GUI Selection

User selects a file directly.

### Watch Directory

```
data/watch-dir
```

Files placed here are automatically detected and processed.

---

## Work Directory

During processing the file is moved to:

```
data/work-dir
```

Inside a dynamically created directory:

```
data/work-dir/<filename>/
```

All intermediate files are stored here.

Example:

```
movie.mp4
↓
data/work-dir/movie/
```

Example contents:

```
audio.wav
transcript.txt
translated.txt
subtitles.srt
```

---

# 4. Processing Stages

## 4.1 Media Preprocessing

For video files:

```
FFmpeg
```

is used to extract audio.

Example:

```
video.mp4
↓
audio.wav
```

---

## 4.2 Speech Recognition (ASR)

The system uses:

```
faster-whisper
```

Advantages:

* CPU optimized
* offline operation
* good accuracy

Output:

```
transcript.txt
```

---

## 4.3 Translation

Two translation engines are supported.

### MarianMT (offline)

```
Helsinki NLP models
```

Fully offline translation.

### DeepL (optional)

Requires API key.

Higher quality but requires internet connection.

---

## 4.4 AI Refiner (Optional)

An optional LLM stage can improve translated text.

Engine:

```
Ollama
```

Recommended model:

```
gemma2:9b
```

Purpose:

* improve grammar
* improve subtitle readability
* correct sentence structures

---

## 4.5 Postprocessing

Final cleanup includes:

* subtitle segmentation
* sentence formatting
* Hungarian grammar adjustments (optional)

---

# 5. Output Handling

Finished files are copied to the directory defined in `.env`:

```
UTO_FELDOGOZO
```

This prevents the pipeline directory from growing indefinitely.

---

# 6. Data Isolation

The system separates production and development environments.

## Production

```
data
python
```

## Development

```
data-new
pythonnew
```

This allows developers to experiment safely without affecting production processing.

---

# 7. Model Storage

Models are stored locally.

```
models_asr
models_translation
```

This ensures full **offline operation**.

---

# 8. Installer System

The installer located in:

```
pythonini
```

automatically prepares a working system.

Installer tasks include:

* creating directory structure
* extracting models
* installing Python dependencies
* generating configuration
* creating desktop launcher

---

# 9. Logging

Logging is currently under development.

Future improvements may include:

* structured logs
* pipeline stage logging
* error diagnostics

---

# 10. Design Philosophy

The system follows several design principles.

### Offline First

The system works fully offline.

### Modular Pipeline

Each stage is independent.

### CPU Friendly

The system is optimized for non-GPU systems.

### Development Safe

Production and development environments are separated.

---

# 11. Versioning

When development reaches a stable state:

1. new code is packaged
2. ZIP archives are generated
3. a new build version is created

The installer packages are stored in:

```
pythonini
```

Older versions can be archived and restored if necessary.

---

# 12. Future Improvements

Possible future features:

* automatic rollback system
* better logging
* GPU acceleration
* additional translation engines
* plugin architecture

---

# Conclusion

The AI Pipeline provides a **modular offline media processing system** designed for accessibility, reliability, and extensibility.

Its architecture enables both **production usage and experimental development** without interference.
