"""Data Types: worked examples from the data_types page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Checking types
# ------------------------------------------------------------
print("\n=== Example 1: Checking types ===")

values = [42, 3.5, "42", True, None, [1, 2], (1, 2), {"a": 1}, {1, 2}]
for v in values:
    print(repr(v), "is", type(v).__name__)


# ------------------------------------------------------------
# Example 2: Why types matter
# ------------------------------------------------------------
print("\n=== Example 2: Why types matter ===")

print(5 + 5)
print("5" + "5")
print(5 * 3)
print("5" * 3)


# ------------------------------------------------------------
# Example 3: Converting input
# ------------------------------------------------------------
print("\n=== Example 3: Converting input ===")

text = "17"            # pretend the user typed 17
print(text + "1")
number = int(text)
print(number + 1)

price = float("4.95")
print(price * 2)


# ------------------------------------------------------------
# Example 4: int() cuts off, round() rounds
# ------------------------------------------------------------
print("\n=== Example 4: int() cuts off, round() rounds ===")

print(int(7.9))
print(round(7.9))
print(int(-2.7))
print(round(2.567, 1))


# ------------------------------------------------------------
# Example 5: Choosing the right collection
# ------------------------------------------------------------
print("\n=== Example 5: Choosing the right collection ===")

# list: order matters and it can change
queue = ["Ava", "Ben"]
queue.append("Cara")

# tuple: fixed values, like coordinates
point = (3, 5)

# dict: look up a value by its key
ages = {"Ava": 13, "Ben": 14}

# set: remove duplicates
colours = set(["red", "blue", "red"])

print(queue)
print(point)
print(ages["Ben"])
print(len(colours))


# ------------------------------------------------------------
# Example 6: Conversions that fail
# ------------------------------------------------------------
print("\n=== Example 6: Conversions that fail ===")

try:
    int("hello")
except ValueError:
    print("'hello' cannot be turned into an int")

try:
    int("3.5")
except ValueError:
    print("'3.5' needs float() first")

print(int(float("3.5")))
