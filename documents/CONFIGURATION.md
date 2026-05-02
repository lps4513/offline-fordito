# AI Pipeline – Configuration Guide

This document explains the configuration system of the **AI Pipeline**.

Most system parameters are stored inside the:

.env

file located in the **project root directory**.

The installer (`AI_INSTALL.py`) automatically generates a default configuration.

Users can modify these settings either:

• manually in the `.env` file
• through the GUI environment editor

---

# 1. System Configuration

These parameters control the **global behaviour** of the pipeline.

BASE_DIR
Root directory of the entire system.

Example:

BASE_DIR=C:/AI_PIPELINE

---

LOG_LEVEL

Controls logging verbosity.

Possible values:

INFO
DEBUG
WARNING
ERROR

Example:

LOG_LEVEL=INFO

---

# 2. Translation Configuration

DEFAULT_LANG

Defines the default translation direction.

Example:

DEFAULT_LANG=en2hu

Other examples:

en2de
de2hu
fr2en

---

DEFAULT_TRANSLATOR

Selects the default translation engine.

Supported engines:

marian
m2m100
nllb
deepl

Example:

DEFAULT_TRANSLATOR=marian

---

CHUNK_SIZE

Defines the number of characters per translation chunk.

This is important for **large documents**.

Example:

CHUNK_SIZE=300

Larger values:

• faster translation
• higher memory usage

Smaller values:

• slower translation
• more stable on weaker machines

---

HU_POSTPROCESS

Enables Hungarian text post-processing.

Example:

HU_POSTPROCESS=1

Possible values:

1 = enabled
0 = disabled

---

# 3. DeepL Configuration (Optional)

DeepL can be used as a **high-quality cloud translator**.

Internet connection is required.

USE_DEEPL

Enable DeepL usage.

Example:

USE_DEEPL=1

---

DEEPL_API_KEY

Insert your DeepL API key here.

Example:

DEEPL_API_KEY=xxxxxxxxxxxx

---

DEEPL_API_URL

API endpoint.

Default:

https://api-free.deepl.com/v2/translate

---

# 4. Speech Recognition Configuration (Faster-Whisper)

The system uses **faster-whisper** for automatic speech recognition.

These parameters strongly influence accuracy and performance.

---

WHISPER_DEVICE

Defines hardware usage.

Possible values:

cpu
cuda

Example:

WHISPER_DEVICE=cpu

---

WHISPER_COMPUTE_TYPE

Defines internal numeric precision.

Possible values:

float32
float16
int8

Example:

WHISPER_COMPUTE_TYPE=float32

Lower precision improves performance but may slightly reduce accuracy.

---

ASR_QUALITY

Controls the model size.

Possible values:

tiny
base
small
medium
large-v2

Example:

ASR_QUALITY=medium

Recommended usage:

tiny → very fast but inaccurate
medium → good balance
large-v2 → best quality but slow

---

ASR_VAD

Voice Activity Detection.

Helps remove silence during transcription.

Possible values:

on
off

Example:

ASR_VAD=off

---

ASR_VAD_MIN_SILENCE_MS

Minimum silence duration.

Example:

ASR_VAD_MIN_SILENCE_MS=350

Higher values:

• fewer subtitle segments

Lower values:

• more segmentation

---

ASR_BEAM_SIZE

Controls transcription search depth.

Example:

ASR_BEAM_SIZE=3

Higher values improve accuracy but increase runtime.

---

NEW_SENTENCE_GAP

Controls subtitle segmentation.

Example:

NEW_SENTENCE_GAP=1.2

Lower values:

• more subtitle blocks

Higher values:

• longer subtitles

---

# 5. Practical Whisper Tuning Recipes

These combinations help solve common problems.

Default

ASR_VAD=off
ASR_BEAM_SIZE=5
ASR_VAD_MIN_SILENCE_MS=350

---

Prevent word repetition

ASR_VAD=on
ASR_BEAM_SIZE=7

Effect:

The system avoids hallucinating speech in silence.

---

Missing words

ASR_BEAM_SIZE=10

Effect:

The model searches more alternatives.

---

Noisy videos

ASR_VAD=on
ASR_VAD_MIN_SILENCE_MS=500

Effect:

Improved segmentation for noisy audio.

---

Low-accuracy transcription

ASR_QUALITY=large-v2

Effect:

Better recognition accuracy.

Trade-off:

Significantly slower processing.

---

# 6. Output Configuration

UTO_FELDOGOZO

Defines the final output location.

Example:

UTO_FELDOGOZO=C:\ProcessedFiles

The pipeline moves finished results to this directory.

This prevents the working directory from growing indefinitely.

---

# 7. AI Refiner Configuration (Ollama)

The system can optionally improve translations using a **local LLM**.

This runs completely offline using **Ollama**.

---

USE_REFINER

Enable or disable the AI refinement step.

Example:

USE_REFINER=1

Values:

1 = enabled
0 = disabled

---

REFINER_HOST

Ollama server address.

Default:

REFINER_HOST=http://localhost:11434

---

REFINER_MODEL

Defines which local model is used.

Example:

REFINER_MODEL=gemma2:9b

Other possible models:

llama3
phi3
mistral

---

REFINER_TEMPERATURE

Controls model creativity.

Example:

REFINER_TEMPERATURE=0.0

Recommended values:

0.0 → deterministic correction
0.2 → mild variation

---

REFINER_TIMEOUT

Maximum allowed processing time.

Example:

REFINER_TIMEOUT=900

Value is measured in seconds.

Large subtitle files may require longer timeouts.

---

# 8. Modifying Configuration

There are two ways to modify configuration.

Method 1 — GUI

Open:

Reszletes Beallitasok (.env)

inside the application GUI.

Edit parameters and click:

Mentés

---

Method 2 — Manual Editing

Open the `.env` file in a text editor.

Example:

Notepad
VSCode
Notepad++

After editing, restart the AI Pipeline.

---

# 9. Recommended Configurations

Low-end CPU systems

ASR_QUALITY=small
ASR_BEAM_SIZE=3
REFINER_MODEL=gemma2:2b

---

Balanced setup

ASR_QUALITY=medium
ASR_BEAM_SIZE=5
REFINER_MODEL=gemma2:9b

---

High quality setup

ASR_QUALITY=large-v2
ASR_BEAM_SIZE=10
REFINER_MODEL=llama3

---

# End of Document
