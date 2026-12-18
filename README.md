# CSV → JSON Converter

Convert CSV files to JSON with a preview. Desktop app for Linux, Windows and macOS.

[![Python](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/) [![Latest Release](https://img.shields.io/github/v/release/jeremy-mccarty/csv-to-json?logo=github&label=Release&color=blue)](https://github.com/jeremy-mccarty/csv-to-json/releases/latest) [![Build](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml/badge.svg)](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## Download

Grab the latest build for your OS from the [Releases page](https://github.com/jeremy-mccarty/csv-to-json/releases/latest): Linux, Windows or macOS. No Python needed.

## Features

- Pick a CSV file and preview it.
- Preview the converted JSON before saving.
- Save the JSON wherever you like.
- Output log for every action.
- Light and dark themes.
- Built with Tkinter and sv_ttk.

## Usage

1. Click **Select CSV File** and pick a `.csv`.
2. Click **Select Output JSON File** and pick where to save the `.json`.
3. Click **Convert CSV → JSON**.
4. Check the **Output Log** for messages or errors.

## Run from source

Requires Python 3.12.

```bash
git clone https://github.com/jeremy-mccarty/csv-to-json.git
cd csv-to-json
python -m venv venv
source venv/bin/activate        # Windows (PowerShell): .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app/main.py
```

## Build

Make a standalone executable with PyInstaller. The result lands in `dist/`.

```bash
pyinstaller --noconfirm --onefile --name CSVtoJSON app/main.py
```

Pushing a version tag such as `v1.0.0` makes GitHub Actions build Windows, macOS and Linux executables and attach them to a new release.

## License

MIT. See [LICENSE](LICENSE).
