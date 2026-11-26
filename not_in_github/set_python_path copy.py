"""Put Python 3.15 at the top of the user PATH (Windows).

- Adds Python315 and Python315\Scripts to the front of the user PATH
- Removes old Python313 entries
- Moves Inkscape\bin to the end so its Python doesn't take over
Run with:  py fix_path.py   (no admin needed)
"""
import ctypes
import os
import winreg

BASE = os.path.expandvars(r"%LOCALAPPDATA%\Programs\Python\Python315")
NEW = [BASE + "\\", BASE + "\\Scripts\\"]


def norm(p):
    return os.path.normcase(os.path.expandvars(p).rstrip("\\/"))


key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment", 0,
                     winreg.KEY_READ | winreg.KEY_WRITE)
try:
    old, kind = winreg.QueryValueEx(key, "Path")
except FileNotFoundError:
    old, kind = "", winreg.REG_EXPAND_SZ

parts = [p for p in old.split(";") if p.strip()]
new_norms = {norm(p) for p in NEW}

kept, inkscape = [], []
for p in parts:
    n = norm(p)
    if n in new_norms or "python313" in n:
        continue                      # drop duplicates and old 3.13
    if "inkscape" in n:
        inkscape.append(p)            # push to the end
    else:
        kept.append(p)

result = NEW + kept + inkscape
winreg.SetValueEx(key, "Path", 0, kind, ";".join(result))
winreg.CloseKey(key)

# Tell Windows the environment changed (new windows pick it up)
HWND_BROADCAST, WM_SETTINGCHANGE, SMTO_ABORTIFHUNG = 0xFFFF, 0x001A, 0x0002
ctypes.windll.user32.SendMessageTimeoutW(
    HWND_BROADCAST, WM_SETTINGCHANGE, 0, "Environment",
    SMTO_ABORTIFHUNG, 5000, ctypes.byref(ctypes.c_ulong()))

print("User PATH is now:")
for p in result:
    print("  ", p)
print("\nClose and reopen VS Code for it to take effect.")