"""Dictionaries: examples using Australian states and capital cities.

A dictionary stores key: value pairs.  dict[key] gives the value.
"""
import copy

# ---------------------------------------------------------------
# 1. Creating dictionaries (five ways)
# ---------------------------------------------------------------
print("--- Creating dictionaries ---")

# a) Curly brackets
eastern = {
    "Victoria": "Melbourne",
    "New South Wales": "Sydney",
    "Queensland": "Brisbane",
}
print(eastern)

# b) dict() with a list of pairs
southern = dict([("South Australia", "Adelaide"), ("Tasmania", "Hobart")])
print(southern)

# c) dict() with keyword arguments (keys must be simple names)
release_years = dict(Python=1991, Java=1995, JavaScript=1995)
print(release_years)

# d) zip() two lists together
states = ["Western Australia", "Northern Territory"]
cities = ["Perth", "Darwin"]
print(dict(zip(states, cities)))

# e) Build it up in a loop
capitals = {}
for i in range(len(states)):
    capitals[states[i]] = cities[i]
print(capitals)

# ---------------------------------------------------------------
# 2. Reading values: [] vs get()
# ---------------------------------------------------------------
print("--- Reading values ---")
print(eastern["Victoria"])                     # Melbourne
print(eastern.get("Victoria"))                 # Melbourne
print(eastern.get("Tasmania"))                 # None (no error)
print(eastern.get("Tasmania", "not listed"))   # not listed

try:
    print(eastern["Tasmania"])
except KeyError as error:
    print("KeyError:", error)

# Keys are case-sensitive
codes = {"Vic": "Melbourne", "VIC": "MELB"}
print(codes["Vic"], codes["VIC"])

# ---------------------------------------------------------------
# 3. Adding, changing and deleting
# ---------------------------------------------------------------
print("--- Adding, changing, deleting ---")
eastern["ACT"] = "Canberra"                    # add
eastern["New South Wales"] = "SYDNEY"          # change
removed = eastern.pop("Queensland")            # delete and keep the value
print("Removed:", removed)
del eastern["ACT"]                             # delete
eastern.update({"Queensland": "Brisbane", "Tasmania": "Hobart"})
print(eastern)
print(len(eastern), "pairs")

# ---------------------------------------------------------------
# 4. Looping
# ---------------------------------------------------------------
print("--- Looping ---")
for state in eastern:                          # keys
    print(state)
for city in eastern.values():                  # values
    print(city)
for state, city in eastern.items():            # both
    print(f"The capital of {state} is {city}")

# ---------------------------------------------------------------
# 5. Counting with a dictionary
# ---------------------------------------------------------------
print("--- Counting ---")
votes = ["koala", "kangaroo", "koala", "wombat", "koala"]
tally = {}
for animal in votes:
    tally[animal] = tally.get(animal, 0) + 1
print(tally)                                   # {'koala': 3, 'kangaroo': 1, 'wombat': 1}
print("Winner:", max(tally, key=tally.get))

# ---------------------------------------------------------------
# 6. fromkeys(): same starting value for every key
# ---------------------------------------------------------------
print("--- fromkeys ---")
scores = dict.fromkeys(["Ava", "Ben", "Cara"], 0)
print(scores)                                  # {'Ava': 0, 'Ben': 0, 'Cara': 0}
scores["Ben"] += 5
print(scores)

# ---------------------------------------------------------------
# 7. Copies: shared, shallow and deep  (Year 9+)
# ---------------------------------------------------------------
print("--- Copies ---")
original = {"name": "Ava", "marks": [80, 90]}

shared = original                  # same dictionary, two names
shallow = original.copy()          # new dictionary, but the list inside is shared
deep = copy.deepcopy(original)     # completely separate copy

original["name"] = "Ava M"
original["marks"].append(100)

print("shared: ", shared)          # sees every change
print("shallow:", shallow)         # name unchanged, but the shared list changed
print("deep:   ", deep)            # nothing changed
