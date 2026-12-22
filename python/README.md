# Python Playground

Hi, hope your day's going well.

This repo is focused on Python challenges and some exercises.

## Working with virtual environment

### Requirements

- Python 3.11 or newer. Some dependencies (e.g. Pillow, FastAPI) no longer support older versions.
- On macOS, plain `python3` may be the system Python 3.9 (`/usr/bin/python3`). Check with ```python3 --version```, and install a newer one with ```brew install python@3.13``` if needed.

### Starting your environment

- Run ```python3.13 -m venv playground_env``` (`playground_env` is already in `.gitignore`)

### Working with your environment

- ```source playground_env/bin/activate``` to start it
- and ```deactivate``` stop it.

### Working with dependencies
- While active, run ```pip freeze > requirements.txt``` to save the installed dependencies into a txt file.
- After activating your environment, run ```pip install -r requirements.txt``` to install the respective dependencies.
