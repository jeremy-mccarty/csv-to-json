
[![Python](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/)  
[![Latest Release](https://img.shields.io/github/v/release/jeremy-mccarty/csv-to-json?logo=github&label=Release&color=blue)](https://github.com/jeremy-mccarty/csv-to-json/releases/latest)
[![CI/CD](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml/badge.svg)](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml)

## Downloads

[![Download Linux](https://img.shields.io/badge/Download-Linux-blue?logo=linux)](https://github.com/jeremy-mccarty/csv-to-json/releases/latest)
[![Download Windows](https://img.shields.io/badge/Download-Windows-brightgreen?logo=windows)](https://github.com/jeremy-mccarty/csv-to-json/releases/latest)
[![Download macOS](https://img.shields.io/badge/Download-macOS-lightgrey?logo=apple)](https://github.com/jeremy-mccarty/csv-to-json/releases/latest)

Convert CSV files to JSON easily across Linux, Windows, and macOS.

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

## Using the Executable

- Download the latest release for your OS from the [Releases page](https://github.com/jeremy-mccarty/csv-to-json/releases).  
- Run the executable; no Python installation required.

## Usage

1. Click **Select CSV File** to pick your `.csv`.  
2. Click **Select Output JSON File** to pick a location for `.json`.  
3. Click **Convert CSV → JSON** to perform the conversion.  
4. Check the **Output Log** for messages or errors.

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

## Building Executables

You can create a standalone executable using PyInstaller:

``` bash
pyinstaller --noconfirm --onefile --name CSVtoJSON app/main.py
```

The executable will be located in the "dist" folder.

## GitHub Actions Auto-Build

## GitHub Actions Auto-Build

- Whenever a tag like `v1.0.0` is pushed, GitHub Actions will:
  1. Build standalone executables for Windows, macOS, and Linux.  
  2. Upload them as artifacts.  
  3. Create a GitHub release with the executables attached.  

- The badge above reflects the **latest workflow status**.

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
