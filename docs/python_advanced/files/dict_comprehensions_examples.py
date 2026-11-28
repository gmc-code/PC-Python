"""Dict Comprehensions: worked examples from the dict_comprehensions page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Loop vs comprehension
# ------------------------------------------------------------
print("\n=== Example 1: Loop vs comprehension ===")

fruit = ["apple", "kiwi", "banana"]

lengths_loop = {}
for f in fruit:
    lengths_loop[f] = len(f)

lengths_comp = {f: len(f) for f in fruit}

print(lengths_loop)
print(lengths_comp)


# ------------------------------------------------------------
# Example 2: Pairing two lists
# ------------------------------------------------------------
print("\n=== Example 2: Pairing two lists ===")

states = ["VIC", "NSW", "QLD", "WA"]
capitals = ["Melbourne", "Sydney", "Brisbane", "Perth"]

lookup = {s: c for s, c in zip(states, capitals)}
print(lookup)
print(lookup["QLD"])


# ------------------------------------------------------------
# Example 3: Changing every value
# ------------------------------------------------------------
print("\n=== Example 3: Changing every value ===")

prices = {"pie": 5.00, "wrap": 6.50, "juice": 3.00}
with_gst = {item: round(price * 1.1, 2) for item, price in prices.items()}
print(with_gst)


# ------------------------------------------------------------
# Example 4: Filtering a dictionary
# ------------------------------------------------------------
print("\n=== Example 4: Filtering a dictionary ===")

stock = {"apples": 12, "pears": 0, "plums": 4, "figs": 0}
in_stock = {k: v for k, v in stock.items() if v > 0}
sold_out = [k for k, v in stock.items() if v == 0]
print(in_stock)
print(sold_out)


# ------------------------------------------------------------
# Example 5: if-else for the value
# ------------------------------------------------------------
print("\n=== Example 5: if-else for the value ===")

marks = {"Ava": 82, "Ben": 47, "Cara": 65}
results = {name: ("Pass" if m >= 50 else "Fail") for name, m in marks.items()}
print(results)


# ------------------------------------------------------------
# Example 6: Swapping keys and values
# ------------------------------------------------------------
print("\n=== Example 6: Swapping keys and values ===")

codes = {"A": "Adelaide", "H": "Hobart", "D": "Darwin"}
by_city = {city: letter for letter, city in codes.items()}
print(by_city)


# ------------------------------------------------------------
# Example 7: Counting letters
# ------------------------------------------------------------
print("\n=== Example 7: Counting letters ===")

word = "mississippi"
counts = {ch: word.count(ch) for ch in set(word)}
print(dict(sorted(counts.items())))


# ------------------------------------------------------------
# Example 8: Averages from lists of marks
# ------------------------------------------------------------
print("\n=== Example 8: Averages from lists of marks ===")

marks = {"Ava": [80, 90, 85], "Ben": [60, 72], "Cara": [95, 88, 91, 99]}
averages = {name: round(sum(m) / len(m), 1) for name, m in marks.items()}
best = max(averages, key=averages.get)
print(averages)
print("Top average:", best)


# ------------------------------------------------------------
# Example 9: From a list of dictionaries
# ------------------------------------------------------------
print("\n=== Example 9: From a list of dictionaries ===")

students = [
    {"name": "Ava", "house": "Blue", "mark": 88},
    {"name": "Ben", "house": "Red", "mark": 74},
    {"name": "Cara", "house": "Blue", "mark": 91},
]
marks = {s["name"]: s["mark"] for s in students}
blue = {s["name"]: s["mark"] for s in students if s["house"] == "Blue"}
print(marks)
print(blue)
