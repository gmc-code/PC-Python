"""Unpacking Iterables: worked examples from the unpacking_iterables page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Unpacking lists, tuples and strings
# ------------------------------------------------------------
print("\n=== Example 1: Unpacking lists, tuples and strings ===")

rgb = (255, 165, 0)
red, green, blue = rgb
print(red, green, blue)

a, b, c = "dog"
print(a, b, c)

first, second = ["gold", "silver"]
print(second)


# ------------------------------------------------------------
# Example 2: Using * to collect the rest
# ------------------------------------------------------------
print("\n=== Example 2: Using * to collect the rest ===")

race = ["Ava", "Ben", "Cara", "Dev", "Eli"]

winner, *others = race
print("Winner:", winner)
print("Others:", others)

*not_last, last = race
print("Last:", last)

first, *middle, final = race
print("Middle:", middle)


# ------------------------------------------------------------
# Example 3: Starred name can be empty
# ------------------------------------------------------------
print("\n=== Example 3: Starred name can be empty ===")

a, *b = [7]
print(a, b)


# ------------------------------------------------------------
# Example 4: Unpacking in a for loop
# ------------------------------------------------------------
print("\n=== Example 4: Unpacking in a for loop ===")

students = [("Ava", 13, "Blue"), ("Ben", 14, "Red")]
for name, age, house in students:
    print(f"{name} is {age} and in {house} house")


# ------------------------------------------------------------
# Example 5: zip() and enumerate()
# ------------------------------------------------------------
print("\n=== Example 5: zip() and enumerate() ===")

names = ["Ava", "Ben", "Cara"]
scores = [88, 75, 93]

for name, score in zip(names, scores):
    print(name, score)

for position, name in enumerate(names, start=1):
    print(position, name)


# ------------------------------------------------------------
# Example 6: Splitting text into variables
# ------------------------------------------------------------
print("\n=== Example 6: Splitting text into variables ===")

line = "Mia,Nguyen,14"
first, last, age = line.split(",")
print(last, first, int(age) + 1)


# ------------------------------------------------------------
# Example 7: Unpacking into function calls and new lists
# ------------------------------------------------------------
print("\n=== Example 7: Unpacking into function calls and new lists ===")

point = [3, 4]

def distance(x, y):
    return (x ** 2 + y ** 2) ** 0.5

print(distance(*point))

evens = [2, 4]
odds = [1, 3]
print([*odds, *evens])
print(*odds, *evens)


# ------------------------------------------------------------
# Example 8: Too many or too few values
# ------------------------------------------------------------
print("\n=== Example 8: Too many or too few values ===")

try:
    a, b = [1, 2, 3]
except ValueError as e:
    print(e)

try:
    a, b, c = [1, 2]
except ValueError as e:
    print(e)
