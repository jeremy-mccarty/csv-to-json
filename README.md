
[![Python](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/)  
[![CI/CD](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml/badge.svg)](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml)  
[![Release](https://img.shields.io/github/v/release/jeremy-mccarty/csv-to-json?sort=semver)](https://github.com/jeremy-mccarty/csv-to-json/releases)  

# CSV → JSON Converter

A simple Python application to convert CSV files to JSON format with a preview and log, built with `Tkinter` and `sv_ttk`.

## Features

* Select a CSV file and preview its contents.
* Preview the converted JSON before saving.
* Save JSON output to a user-specified location.
* Scrollable text areas for CSV and JSON.
* Output log for user actions.
* Dark/Light theme support via sv_ttk.
* Works on Windows, Linux, and macOS.

## Installation

1. Clone the repository:

``` bash
git clone https://github.com/
<username>/csv-to-json.git
cd csv-to-json
```

2. Create a Python virtual environment:

``` bash
python -m venv venv
```

3. Activate the virtual environment:

Linux/macOS:
``` bash
source venv/bin/activate
```

Windows (PowerShell):
``` bash
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:
``` bash
pip install -r requirements.txt
```

## Running the App

With the virtual environment active, run:

``` bash
python app/main.py
```

## Usage

1. Open the app.
2. Click "Select CSV File" to choose a CSV file.
3. The CSV content will display in the "File Contents" area.
4. Preview the converted JSON in the "Result Preview" area.
5. Click "Select Output JSON File" to choose a save location.
6. Click "Convert CSV → JSON" to save the file.
7. Review messages in the "Output Log".

## Building Executables

You can create a standalone executable using PyInstaller:

``` bash
pyinstaller --noconfirm --onefile --name CSVtoJSON app/main.py
```

The executable will be located in the "dist" folder.

## GitHub Actions Auto-Build

CI/CD workflow automatically builds executables for Windows, Linux, and macOS.

Build artifacts are attached to GitHub releases.

Tags like v1.0.0 trigger automatic releases.

The workflow uses pyinstaller and ncipollo/release-action.

## Release Guide

Push a version tag:

``` bash
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actions will automatically:
* Build executables for all supported OSes.
* Upload artifacts to a GitHub release.
* Generate release notes automatically.

## License

MIT License — see the LICENSE file for details.
