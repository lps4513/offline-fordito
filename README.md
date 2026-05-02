AI Offline Media Processing Pipeline
A fully offline AI processing pipeline for speech recognition, translation, and intelligent post-processing of videos and documents.

The system automatically processes files placed into a monitored folder and performs:

speech-to-text transcription (ASR)

machine translation

domain-specific dictionary processing

AI-based linguistic refinement

automatic output file organization

The pipeline is controlled via a graphical user interface (GUI) and can run fully offline (except when optional online translation services are used).

Key Features
✅ Fully offline AI processing

✅ Automatic watch-folder pipeline

✅ Speech recognition using Faster-Whisper

✅ Multiple translation engines (MarianMT, M2M100, DeepL)

✅ Domain-specific dictionary system

✅ AI stylistic refinement (Ollama / Gemma)

✅ Simple GUI control panel

✅ Automatic project folder management

✅ Versioned development environment

✅ Recovery tools for interrupted processing

Installation
The installation is handled by the automated installer located in the pythonini folder.
Run the installer with:

bash
setup.bat
The installer will:

create the required directory structure,

unpack Python modules and AI models (if available),

install dependencies,

generate the .env configuration file,

create a desktop shortcut (START_AI.bat).

Important note about the models:
The large AI models (AI_MODELS_ASR.zip, AI_MODELS_TRANSLATION.zip)
are not part of this repository due to their size. If they are missing,
the pipeline will automatically download the required models from Hugging Face
the first time they are needed, provided an internet connection is available.
After download, the system will run fully offline again.

System Requirements
Software	Purpose
Python 3.11+	Runtime environment
FFmpeg	Media processing
Ollama	Local AI text refinement
gemma2:9b model	Recommended LLM for refinement
(Optional: DeepL API key for cloud translation.)

Usage
Launch the system using the desktop shortcut or directly with:

bash
START_AI.bat
This script automatically detects whether it is running from the development (pythonnew) or production (python) environment, activates the virtual environment, and starts the GUI and the processing pipeline.

Place files to be processed in the data/watch-dir folder; finished outputs will appear in the destination folder defined in the .env file.

Documentation
Detailed documentation is available in the documents folder:

ARCHITECTURE.md – System architecture overview

CONFIGURATION.md – Configuration guide

DEVELOPER.md – Developer documentation

HUMAN_COMFORT.md – Subtitle comfort optimizer

INSTALLATION.md – Installation guide

PIPELINE_FLOW.md – Internal processing flow

SCRIPT_MAP.md – Code structure map

License
This project is licensed under the MIT License – see the LICENSE file for details.

Contributing
Contributions are welcome! Please read CONTRIBUTING.md for guidelines on how to get involved.

Contact / Author
Independent AI system developed as an experimental offline AI pipeline for automated translation workflows.

