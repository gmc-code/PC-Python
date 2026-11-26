"""
Make Python 3.15 the version that runs when you type `python` (Windows).

- Removes any Python 3.14 folders from your *user* PATH
- Puts the Python 3.15 folder and its Scripts folder at the front
- No admin rights needed (it only changes your own account's PATH)

Run it once, then close and reopen VS Code / any terminals.
"""

import os
import winreg
import ctypes

OLD_VERSION = "314"     # folders containing this are removed
NEW_VERSION = "315"

local = os.environ["LOCALAPPDATA"]

# Places the python.org installer / Python install manager put 3.15
candidates = [
    os.path.join(local, "Programs", "Python", "Python" + NEW_VERSION),
    os.path.join(local, "Python", "pythoncore-3.15-64"),
    os.path.join("C:\\Program Files", "Python" + NEW_VERSION),
]

new_folder = None
for folder in candidates:
    if os.path.isfile(os.path.join(folder, "python.exe")):
        new_folder = folder
        break

if new_folder is None:
    print("Couldn't find Python 3.15. Looked in:")
    for folder in candidates:
        print("   ", folder)
    print("Install Python 3.15 first, or add its folder to the list above.")
    raise SystemExit(1)

new_entries = [new_folder, os.path.join(new_folder, "Scripts")]

# ---------- read the current user PATH ----------
key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment", 0,
                     winreg.KEY_READ | winreg.KEY_WRITE)
try:
    old_path, value_type = winreg.QueryValueEx(key, "Path")
except FileNotFoundError:
    old_path, value_type = "", winreg.REG_EXPAND_SZ

entries = [e for e in old_path.split(";") if e.strip()]

# ---------- remove old Python and any existing 3.15 entries ----------
def is_python_folder(entry, version):
    e = os.path.expandvars(entry).lower().rstrip("\\")
    return ("python" + version) in e or ("pythoncore-3." + version[1:]) in e

kept = []
removed = []
for e in entries:
    if is_python_folder(e, OLD_VERSION) or is_python_folder(e, NEW_VERSION):
        removed.append(e)
    else:
        kept.append(e)

final = new_entries + kept

# ---------- save it ----------
winreg.SetValueEx(key, "Path", 0, value_type, ";".join(final))
winreg.CloseKey(key)

# Tell Windows the PATH has changed (so new windows pick it up)
HWND_BROADCAST = 0xFFFF
WM_SETTINGCHANGE = 0x001A
ctypes.windll.user32.SendMessageTimeoutW(
    HWND_BROADCAST, WM_SETTINGCHANGE, 0, "Environment", 2, 5000, None)

print("Removed from PATH:")
for e in removed:
    print("   ", e)
print("Added to the front of PATH:")
for e in new_entries:
    print("   ", e)
print("\nDone. Close and reopen VS Code / terminals, then check with:")
print("    python --version")
