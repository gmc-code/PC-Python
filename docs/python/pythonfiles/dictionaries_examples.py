"""Dictionaries: worked examples from the dictionaries page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: A student record
# ------------------------------------------------------------
print("\n=== Example 1: A student record ===")

student = {"name": "Zoe", "year": 8, "house": "Blue"}

print(student["name"])
student["year"] = 9              # change
student["sport"] = "netball"     # add
del student["house"]             # delete
print(student)
print(len(student))


# ------------------------------------------------------------
# Example 2: Safe lookups with get()
# ------------------------------------------------------------
print("\n=== Example 2: Safe lookups with get() ===")

prices = {"pie": 5.50, "sausage roll": 4.00}

print(prices.get("pie"))
print(prices.get("sushi"))
print(prices.get("sushi", "not sold here"))

item = "chips"
if item in prices:
    print(item, "costs", prices[item])
else:
    print(item, "is not on the menu")


# ------------------------------------------------------------
# Example 3: Looping three ways
# ------------------------------------------------------------
print("\n=== Example 3: Looping three ways ===")

capitals = {"NSW": "Sydney", "VIC": "Melbourne", "QLD": "Brisbane"}

for state in capitals:
    print(state, end=" ")
print()

for city in capitals.values():
    print(city, end=" ")
print()

for state, city in capitals.items():
    print(f"The capital of {state} is {city}")


# ------------------------------------------------------------
# Example 4: Counting with a dictionary
# ------------------------------------------------------------
print("\n=== Example 4: Counting with a dictionary ===")

votes = ["pizza", "tacos", "pizza", "sushi", "pizza", "tacos"]
tally = {}
for food in votes:
    if food in tally:
        tally[food] += 1
    else:
        tally[food] = 1
print(tally)


# ------------------------------------------------------------
# Example 5: Counting letters with get()
# ------------------------------------------------------------
print("\n=== Example 5: Counting letters with get() ===")

word = "banana"
counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)


# ------------------------------------------------------------
# Example 6: Finding the highest score
# ------------------------------------------------------------
print("\n=== Example 6: Finding the highest score ===")

scores = {"Ava": 82, "Ben": 95, "Cara": 78}
best_name = ""
best_score = 0
for name, score in scores.items():
    if score > best_score:
        best_name = name
        best_score = score
print(best_name, "has the top score of", best_score)


# ------------------------------------------------------------
# Example 7: Values can be lists
# ------------------------------------------------------------
print("\n=== Example 7: Values can be lists ===")

timetable = {
    "Monday": ["Maths", "Science", "PE"],
    "Tuesday": ["English", "Digital Tech"],
}
timetable["Tuesday"].append("Art")
for day, subjects in timetable.items():
    print(day, "->", ", ".join(subjects))


# ------------------------------------------------------------
# Example 8: A list of dictionaries
# ------------------------------------------------------------
print("\n=== Example 8: A list of dictionaries ===")

books = [
    {"title": "Holes", "pages": 272},
    {"title": "Wonder", "pages": 310},
]
total = 0
for book in books:
    print(book["title"], book["pages"])
    total += book["pages"]
print("Total pages:", total)
