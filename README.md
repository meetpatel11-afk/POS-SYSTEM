# Bhavani_Agro_POS

Bhavani_Agro_POS is a Python-based point-of-sale (POS) application for agricultural retail. This repository contains the application source, configuration, and tests.

## Requirements
- Python 3.8+ (use the included .venv if provided)
- See requirements.txt for Python dependencies

## Setup
1. Create and activate a virtual environment (optional but recommended):
   - Windows (PowerShell): python -m venv .venv; .\.venv\Scripts\Activate.ps1
   - Windows (cmd): python -m venv .venv && .\.venv\Scripts\activate.bat
2. Install dependencies:
   pip install -r requirements.txt

## Running
Start the application (example):

    python run.py

Adjust according to app configuration (see config.py and the `app/` package).

## Tests
Run tests with pytest:

    pytest

## Project structure
- app/         - Application package with modules and blueprints
- run.py       - Application entry point
- config.py    - Configuration settings
- requirements.txt - Python dependencies
- tests/       - Test suite

## Notes
- Check the `instance/` directory for environment-specific configuration and secrets (do not commit secrets).
- If a virtual environment is included (\.venv), activate it before installing dependencies.

## Contact
Project generated in the workspace: C:\\Users\\Student\\Bhavani_Agro_POS
