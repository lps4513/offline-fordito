# AI Pipeline – Developer Guide

This document explains how developers can extend, modify, and contribute to the AI Pipeline system.
The project was designed with a **dual-environment architecture** that allows safe experimentation without affecting the production system.

---

## 1. Development Philosophy
The system separates development and production environments.
* Production environment: `python/`
* Development environment: `pythonnew/`

The development directory is a full copy of the production code where developers can safely modify modules. The system automatically detects which environment is active based on the folder name, ensuring production data (`data/`) is never accidentally corrupted by development testing (`data-new/`).

---

## 2. Creating a Development Environment
1. Copy the production directory: `python` → `pythonnew`
2. Modify code inside the `pythonnew` directory.
3. Start the development version using `START_AI.bat` inside the `pythonnew` folder.

The GUI will clearly display: **!!! FEJLESZTOI KORNYEZET (TEST LABOR) !!!**

---

## 3. Debugging the Pipeline
The system logs activity to environment-specific log files:
* Production log: `pipeline_python.log`
* Development log: `pipeline_pythonnew.log`

**The Diagnostic Tool (`debug.bat`):**
Located in the development folder, `debug.bat` opens a persistent console window alongside the GUI. If the GUI crashes silently, this console will display the raw Python Traceback and memory allocation errors, making bug hunting significantly easier.

---

## 4. Version Release Workflow
When development reaches a stable state:
1. Run `publish.bat` from the root directory.
2. The system executes `publish_release.py`.
3. It increments the version, creates a backup ZIP of the old `python` folder, and deploys `pythonnew` as the new production environment.

---

## 5. Building New Installer Packages
Installer packages are generated using `make_install_zips.py` in the `pythonini` folder.
Generated packages (`PYTHON_CODE.zip`, `AI_MODELS_ASR.zip`, etc.) are used by `AI_INSTALL.py` to deploy the software on new machines.