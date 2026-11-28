"""Enumerate: worked examples from the enumerate page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Enumerate basics
# ------------------------------------------------------------
print("\n=== Enumerate basics ===")

fruit = ['apple', 'banana', 'cherry']

print(list(enumerate(fruit)))
print(dict(enumerate(fruit)))


# ------------------------------------------------------------
# Enumerate basics
# ------------------------------------------------------------
print("\n=== Enumerate basics ===")

fruit = ['apple', 'banana', 'cherry']

for num, element in enumerate(fruit):
    print(num, element, end="; ")


# ------------------------------------------------------------
# Starting from 1
# ------------------------------------------------------------
print("\n=== Starting from 1 ===")

podium = ["Ava", "Ben", "Cara"]
for place, name in enumerate(podium, start=1):
    print(f"{place}. {name}")


# ------------------------------------------------------------
# Enumerating a string
# ------------------------------------------------------------
print("\n=== Enumerating a string ===")

word = "python"
for position, letter in enumerate(word):
    if letter in "aeiou":
        print("Vowel", letter, "at index", position)


# ------------------------------------------------------------
# Enumerating dictionaries
# ------------------------------------------------------------
print("\n=== Enumerating dictionaries ===")

shapes = {'a': 'triangle', 'b': 'square', 'c': 'pentagon'}

for num, key in enumerate(shapes):
    print(num, key, end="; ")


# ------------------------------------------------------------
# Enumerating dictionaries
# ------------------------------------------------------------
print("\n=== Enumerating dictionaries ===")

shapes = {'a': 'triangle', 'b': 'square', 'c': 'pentagon'}

for num, value in enumerate(shapes.values()):
    print(num, value, end="; ")


# ------------------------------------------------------------
# Enumerating dictionaries
# ------------------------------------------------------------
print("\n=== Enumerating dictionaries ===")

shapes = {'a': 'triangle', 'b': 'square', 'c': 'pentagon'}

for num, (key, value) in enumerate(shapes.items()):
    print(num, key, value, end="; ")


# ------------------------------------------------------------
# Example: Finding positions of a value
# ------------------------------------------------------------
print("\n=== Example: Finding positions of a value ===")

rolls = [3, 6, 2, 6, 1, 6]
sixes = [i for i, roll in enumerate(rolls) if roll == 6]
print("Sixes rolled on throws:", sixes)


# ------------------------------------------------------------
# Example: A numbered menu
# ------------------------------------------------------------
print("\n=== Example: A numbered menu ===")

menu = ["Start game", "Load game", "Settings", "Quit"]
for number, option in enumerate(menu, start=1):
    print(f"[{number}] {option}")

choice = 3                      # pretend the user typed 3
print("You chose:", menu[choice - 1])


# ------------------------------------------------------------
# Example: Changing items in place
# ------------------------------------------------------------
print("\n=== Example: Changing items in place ===")

prices = [10, 25, 8, 40]
for i, price in enumerate(prices):
    if price > 20:
        prices[i] = price * 0.9       # 10% off expensive items
print(prices)


# ------------------------------------------------------------
# Example: Line numbers for text
# ------------------------------------------------------------
print("\n=== Example: Line numbers for text ===")

poem_lines = ["Roses are red", "Violets are blue", "Python is fun"]
for line_no, line in enumerate(poem_lines, 1):
    print(f"{line_no:>3}: {line}")


# ------------------------------------------------------------
# Example: Comparing with the item before
# ------------------------------------------------------------
print("\n=== Example: Comparing with the item before ===")

temps = [18, 21, 19, 24, 26]
for i, t in enumerate(temps):
    if i > 0 and t > temps[i - 1]:
        print(f"Day {i + 1} was warmer than day {i}")
