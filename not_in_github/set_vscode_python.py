"""
Make Python 3.15 the default Python interpreter in VS Code (Windows).

- Finds Python 3.15 on this computer
- Sets "python.defaultInterpreterPath" in your VS Code user settings.json
- Makes a backup of settings.json first (settings.json.bak)
- Keeps all your other settings and comments as they are

Close VS Code before running, then reopen it afterwards.
"""

import os
import re
import json
import shutil
import subprocess

VERSION = "3.15"

# ---------- 1. find Python 3.15 ----------
def find_python():
    # first ask the py launcher where 3.15 is
    try:
        result = subprocess.run(
            ["py", "-" + VERSION, "-c", "import sys; print(sys.executable)"],
            capture_output=True, text=True, timeout=20)
        exe = result.stdout.strip()
        if result.returncode == 0 and os.path.isfile(exe):
            return exe
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    # otherwise look in the usual install folders
    local = os.environ["LOCALAPPDATA"]
    short = VERSION.replace(".", "")
    for folder in [
        os.path.join(local, "Programs", "Python", "Python" + short),
        os.path.join(local, "Python", "pythoncore-" + VERSION + "-64"),
        os.path.join("C:\\Program Files", "Python" + short),
    ]:
        exe = os.path.join(folder, "python.exe")
        if os.path.isfile(exe):
            return exe
    return None


# ---------- 2. put the setting into settings.json ----------
def set_interpreter(text, exe):
    key = '"python.defaultInterpreterPath"'
    value = json.dumps(exe)                 # adds quotes and doubles the backslashes

    pattern = re.compile(key + r'\s*:\s*"(?:[^"\\]|\\.)*"')
    if pattern.search(text):
        # setting already there - just change its value
        return pattern.sub(lambda m: key + ": " + value, text, count=1)

    # setting not there - add it straight after the first {
    start = text.find("{")
    if start == -1:
        return "{\n    " + key + ": " + value + "\n}\n"
    rest = text[start + 1:]
    if rest.strip() in ("}", ""):
        return text[:start] + "{\n    " + key + ": " + value + "\n}\n"
    return text[:start + 1] + "\n    " + key + ": " + value + "," + rest


def main():
    exe = find_python()
    if exe is None:
        print("Couldn't find Python " + VERSION + ". Install it first, then run this again.")
        raise SystemExit(1)
    print("Found Python " + VERSION + " at:\n    " + exe)

    settings = os.path.join(os.environ["APPDATA"], "Code", "User", "settings.json")
    os.makedirs(os.path.dirname(settings), exist_ok=True)

    if os.path.isfile(settings):
        shutil.copy(settings, settings + ".bak")
        with open(settings, encoding="utf-8") as f:
            text = f.read()
        print("Backed up settings to:\n    " + settings + ".bak")
    else:
        text = "{}\n"

    with open(settings, "w", encoding="utf-8") as f:
        f.write(set_interpreter(text, exe))

    print("Updated:\n    " + settings)
    print("\nDone. Reopen VS Code.")
    print("If a folder still uses 3.14, press Ctrl+Shift+P and run")
    print("'Python: Select Interpreter' in that folder once.")


if __name__ == "__main__":
    main()
