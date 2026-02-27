# CSV → JSON Converter

[![Python](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/)  
[![CI/CD](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml/badge.svg)](https://github.com/jeremy-mccarty/csv-to-json/actions/workflows/build.yml)  
[![Release](https://img.shields.io/github/v/release/jeremy-mccarty/csv-to-json?sort=semver)](https://github.com/jeremy-mccarty/csv-to-json/releases)  

A simple Python desktop application to convert CSV files to JSON format with a live preview, built with **Tkinter** and **sv_ttk** (modern theme).  

---

## Features

- Select a CSV file and preview its contents.
- Preview the converted JSON before saving.
- Choose the output JSON file location.
- Scrollable text areas for CSV and JSON.
- Output log for user actions.
- Cross-platform: Windows, Linux, macOS.
- Modern dark/light theme via **sv_ttk**.

---

## Requirements

- Python 3.12+
- Packages:
  - `sv_ttk`
  - `pyinstaller` (for building executables)

Install dependencies:

```bash
pip install sv_ttk pyinstaller
