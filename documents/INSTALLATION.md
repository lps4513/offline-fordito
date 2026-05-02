Installation Guide
This document guides you through the installation of the AI Offline Media Processing Pipeline.
The process is automated by the installer located in the pythonini folder, so most steps can be completed with a single command.

1. System Requirements
Ensure the following software is available on your machine before installation:

Software	Version / Note	Check
Python	3.11 or newer	python --version
FFmpeg	Any recent version (for media processing)	ffmpeg -version
Ollama	Optional, for AI refinement	ollama list
git	Optional (for cloning the source code)	git --version
Recommended: If you plan to use the AI style refiner, pull the gemma2:9b (or another) model into Ollama:

bash
ollama pull gemma2:9b
DeepL API key (optional): Required for cloud-based translation, can be obtained from the DeepL website.

2. Obtaining the Installer
The installer files are located in the pythonini directory. You can obtain them in two ways:

a) Cloning from GitHub (for developers)

bash
git clone https://github.com/<username>/<repo>.git
cd <repo>/pythonini
b) Pre-packaged ZIP (for users)
Download the latest pythonini.zip from the Releases page and extract it to any folder.

3. Running the Installer
Open a command prompt in the pythonini folder (e.g., cmd or PowerShell).

Run the installer:

bash
setup.bat
The installer (AI_INSTALL.py) will then perform the following steps:

Creates the required directory structure (python, models_asr, models_translation, data-new/, venv/, etc.).

If PYTHON_CODE.zip is present next to the installer, extracts it into the python folder.

If AI_MODELS_ASR.zip and AI_MODELS_TRANSLATION.zip are present, extracts them into the respective model folders.

Generates a default .env configuration file in the system root.

Installs the necessary Python packages into a virtual environment (venv).

Places a desktop shortcut (AI Pipeline.lnk) pointing to START_AI.bat.

Adds the system root directory to the user's PATH environment variable for easy access.

4. Model Handling – Important Note
The speech recognition (Faster-Whisper) and translation (MarianMT/M2M100) models are several GB in size, therefore they are not part of this GitHub repository.

The installer handles this flexibly:

If the AI_MODELS_*.zip files are present next to the installer, they will be extracted. This is typical when using the full package from Releases.

If the ZIP files are missing, the installer warns that the models will need to be downloaded on first run.

How does the model download work?
During the first production run, if a required model is not found in the local models_asr / models_translation folders and an internet connection is available, the system automatically downloads it from Hugging Face. After the download, the model is stored locally and the system will run completely offline from then on.

Tip: If you are installing on a machine without internet access, ensure that the AI_MODELS_*.zip files are placed next to the installer, or manually copy the model folders from another machine.

5. First Steps After Installation
Once the installer finishes, a desktop shortcut named AI Pipeline will appear.

Double-click it to launch the system.

After the GUI loads, the pipeline immediately starts watching the data/watch-dir folder.

Place a video, audio file, subtitle, or document in the watched folder, and processing will start automatically.

Finished files can be found in the output folder defined in .env (UTO_FELDOGOZO).

6. Customizing the Configuration
The installer creates a working default configuration. To modify it (e.g., different language pair, finer speech recognition), use the GUI's Detailed Settings menu or directly edit the .env file in the system root.

For full details on the available settings, read the CONFIGURATION.md document.

7. Manual Installation for Developers (After GitHub Clone)
If you cloned the repository and prefer not to use setup.bat, set up the environment manually:

bash
# 1. Create a virtual environment (in the repo root)
python -m venv venv

# 2. Activate it
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux / macOS

# 3. Install dependencies
pip install -r python\requirements.txt

# 4. Create the .env file manually (use the template from pythonini/.env.example, or copy from elsewhere)
# 5. Models will be downloaded automatically on first run.
Launch:

bash
python python\START_AI.bat
(On Windows, you can also run START_AI.bat directly from the python folder.)

8. FAQ / Troubleshooting
The installer reports that PYTHON_CODE.zip is missing.
→ This happens if you are not using the pre-packaged release. In a cloned repository, the code already exists in the python folder, so the installer proceeds without issues.

The GUI starts, but processing fails because models are missing and there is no internet.
→ Obtain the model files from another machine and copy them into the models_asr and models_translation folders.

The desktop shortcut was not created.
→ Manually create a shortcut pointing to <installation_directory>\python\START_AI.bat.

