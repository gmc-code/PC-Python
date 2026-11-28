"""Json Files: worked examples from the json_files page.

Run this file and compare the output with the page.
The examples use paths like files/months.csv, so run it from the python_files
folder (the folder that contains the files folder).
"""

# ------------------------------------------------------------
# Example 1: Python to JSON text and back
# ------------------------------------------------------------
print("\n=== Example 1: Python to JSON text and back ===")

import json

student = {"name": "Ava", "year": 8, "subjects": ["Maths", "Science"], "captain": False, "locker": None}

text = json.dumps(student)
print(text)
print(type(text))

back = json.loads(text)
print(back["subjects"][1])
print(type(back))


# ------------------------------------------------------------
# Example 2: Pretty printing
# ------------------------------------------------------------
print("\n=== Example 2: Pretty printing ===")

import json

pet = {"name": "Rex", "tricks": ["sit", "roll"], "age": 4}
print(json.dumps(pet, indent=4, sort_keys=True))


# ------------------------------------------------------------
# Example 3: Reading the months file
# ------------------------------------------------------------
print("\n=== Example 3: Reading the months file ===")

import json

with open("files/months.json", "r") as f:
    data = json.load(f)

months = data["months"]
print(len(months), "months")
print(months[0])
print([m["Abbr"] for m in months if m["Month"].startswith("J")])


# ------------------------------------------------------------
# Example 4: Reaching into nested JSON
# ------------------------------------------------------------
print("\n=== Example 4: Reaching into nested JSON ===")

import json

with open("files/employees.json", "r") as f:
    data = json.load(f)

workers = data["employees"]["office_worker"]
for w in workers:
    print(w["firstName"], w["lastName"])

writer = data["employees"]["writer"]
print("Writer:", writer["firstName"])


# ------------------------------------------------------------
# Example 5: Saving a high score table
# ------------------------------------------------------------
print("\n=== Example 5: Saving a high score table ===")

import json

scores = [{"name": "Ava", "score": 420}, {"name": "Ben", "score": 380}]

with open("files/scores.json", "w") as f:
    json.dump(scores, f, indent=4)

with open("files/scores.json", "r") as f:
    loaded = json.load(f)

loaded.append({"name": "Cara", "score": 450})
loaded.sort(key=lambda s: s["score"], reverse=True)
for rank, s in enumerate(loaded, 1):
    print(rank, s["name"], s["score"])


# ------------------------------------------------------------
# Example 6: What changes in the round trip
# ------------------------------------------------------------
print("\n=== Example 6: What changes in the round trip ===")

import json

original = {1: "one", "point": (3, 4), "ok": True}
back = json.loads(json.dumps(original))
print(original)
print(back)


# ------------------------------------------------------------
# Example 7: Handling bad JSON
# ------------------------------------------------------------
print("\n=== Example 7: Handling bad JSON ===")

import json

for text in ['{"a": 1}', "{'a': 1}", '[1, 2, 3,]']:
    try:
        print(json.loads(text))
    except json.JSONDecodeError as error:
        print("Invalid JSON:", text, "->", error.msg)


# ------------------------------------------------------------
# Example 8: Settings file with defaults
# ------------------------------------------------------------
print("\n=== Example 8: Settings file with defaults ===")

import json

defaults = {"volume": 5, "theme": "light"}

try:
    with open("files/settings.json") as f:
        settings = json.load(f)
except FileNotFoundError:
    settings = defaults.copy()

settings["theme"] = "dark"
with open("files/settings.json", "w") as f:
    json.dump(settings, f, indent=2)

with open("files/settings.json") as f:
    print(f.read())
