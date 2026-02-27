import os
import shutil
import subprocess
import sys
import platform
from datetime import datetime
import zipfile

APP_NAME = "CSVtoJSON"
ENTRY_FILE = "main.py"
VERSION = "1.0.0"

def clean():
    print("Cleaning old builds...")
    for folder in ["build", "dist", "release"]:
        if os.path.exists(folder):
            shutil.rmtree(folder)
    if os.path.exists(f"{ENTRY_FILE}.spec"):
        os.remove(f"{ENTRY_FILE}.spec")

def build():
    print("Building executable...")
    subprocess.run([
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--collect-all", "sv_ttk",
        "--name", APP_NAME,
        ENTRY_FILE
    ], check=True)

def package():
    os.makedirs("release", exist_ok=True)

    system = platform.system()
    ext = ".exe" if system == "Windows" else ""
    binary_name = APP_NAME + ext

    src = os.path.join("dist", binary_name)
    dst = os.path.join("release", binary_name)

    shutil.copy(src, dst)

    zip_name = f"{APP_NAME}_{VERSION}_{system}.zip"
    zip_path = os.path.join("release", zip_name)

    print("Creating zip package...")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(dst, binary_name)

    print("\nBuild complete!")
    print(f"Release zip: release/{zip_name}")

if __name__ == "__main__":
    clean()
    build()
    package()