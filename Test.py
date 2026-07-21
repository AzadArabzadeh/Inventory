import os
from pathlib import Path

from PIL import Image

try:
    from win32com.client import Dispatch
except ImportError:
    raise SystemExit(
        "pywin32 is not installed.\n"
        "Run this first:\n"
        "pip install pywin32"
    )

# =========================
# CONFIGURATION
# =========================
project_dir = r"C:\Users\Administrator\PycharmProjects\InventorySEO2"
python_exe = r"C:\Users\Administrator\PycharmProjects\InventorySEO2\.venv\Scripts\python.exe"
app_file = "app.py"
app_url = "http://127.0.0.1:5000"

shortcut_name = "Inventory Flow App"
batch_name = "Inventory Flow App.bat"

# Existing PNG image path
png_icon_path = r"C:\Users\Administrator\Desktop\Inventory.png"

# ICO file that will be created automatically
ico_output_path = r"C:\Users\Administrator\PycharmProjects\InventorySEO2\inventory.ico"
# =========================


def validate_file(path, label):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"{label} not found:\n{path}")


def validate_dir(path, label):
    if not os.path.isdir(path):
        raise FileNotFoundError(f"{label} not found:\n{path}")


# Validate required paths
validate_dir(project_dir, "Project directory")
validate_file(python_exe, "Python executable")
validate_file(os.path.join(project_dir, app_file), "Flask app file")
validate_file(png_icon_path, "PNG icon file")

# Convert PNG to ICO
img = Image.open(png_icon_path)
img.save(ico_output_path, format='ICO', sizes=[(256, 256)])

# Desktop path
desktop = Path.home() / "Desktop"
batch_path = desktop / batch_name
shortcut_path = desktop / f"{shortcut_name}.lnk"

# Create batch launcher
batch_content = f'''@echo off
title {shortcut_name}
cd /d "{project_dir}"
start "Flask Server" cmd /k "{python_exe}" "{app_file}"
timeout /t 3 /nobreak > nul
start "" "{app_url}"
exit
'''

with open(batch_path, "w", encoding="utf-8") as f:
    f.write(batch_content)

# Create Windows shortcut
shell = Dispatch("WScript.Shell")
shortcut = shell.CreateShortCut(str(shortcut_path))
shortcut.Targetpath = str(batch_path)
shortcut.WorkingDirectory = project_dir
shortcut.IconLocation = ico_output_path
shortcut.Description = f"Launch {shortcut_name}"
shortcut.save()

print("Desktop launcher created successfully.")
print(f"ICO file:    {ico_output_path}")
print(f"Batch file:  {batch_path}")
print(f"Shortcut:    {shortcut_path}")
