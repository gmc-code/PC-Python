"""Tuples: worked examples from the tuples page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Creating and reading tuples
# ------------------------------------------------------------
print("\n=== Example 1: Creating and reading tuples ===")

days = ("Mon", "Tue", "Wed", "Thu", "Fri")
print(days[0])
print(days[-1])
print(days[1:3])
print(len(days))
print("Sat" in days)


# ------------------------------------------------------------
# Example 2: The one-item tuple
# ------------------------------------------------------------
print("\n=== Example 2: The one-item tuple ===")

not_a_tuple = (5)
a_tuple = (5,)
print(type(not_a_tuple))
print(type(a_tuple))


# ------------------------------------------------------------
# Example 3: Tuples cannot change
# ------------------------------------------------------------
print("\n=== Example 3: Tuples cannot change ===")

rgb = (255, 128, 0)
try:
    rgb[0] = 100
except TypeError as error:
    print("Error:", error)

# Make a new tuple instead
rgb = (100,) + rgb[1:]
print(rgb)


# ------------------------------------------------------------
# Example 4: Unpacking coordinates
# ------------------------------------------------------------
print("\n=== Example 4: Unpacking coordinates ===")

start = (2, 5)
end = (8, 13)

x1, y1 = start
x2, y2 = end
distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print("Distance:", distance)


# ------------------------------------------------------------
# Example 5: Returning two values from a function
# ------------------------------------------------------------
print("\n=== Example 5: Returning two values from a function ===")

def min_max(numbers):
    return min(numbers), max(numbers)

result = min_max([7, 3, 9, 1])
print(result)

low, high = min_max([7, 3, 9, 1])
print("Lowest:", low, "Highest:", high)


# ------------------------------------------------------------
# Example 6: A list of tuples
# ------------------------------------------------------------
print("\n=== Example 6: A list of tuples ===")

results = [("Ava", 87), ("Ben", 72), ("Cara", 95)]
for name, score in results:
    print(f"{name:<6}{score}")


# ------------------------------------------------------------
# Example 7: Changing a tuple by converting it
# ------------------------------------------------------------
print("\n=== Example 7: Changing a tuple by converting it ===")

sizes = ("S", "M", "L")
temp = list(sizes)
temp.append("XL")
sizes = tuple(temp)
print(sizes)
