"""Operators Identity: worked examples from the operators_identity page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Same value, different objects
# ------------------------------------------------------------
print("\n=== Same value, different objects ===")

list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a          # list_c is another name for list_a

print(list_a == list_b)  # same values?
print(list_a is list_b)  # same object?
print(list_a is list_c)


# ------------------------------------------------------------
# Why it matters
# ------------------------------------------------------------
print("\n=== Why it matters ===")

list_a = [1, 2, 3]
list_c = list_a
list_c.append(4)

print(list_a)            # list_a changed too!
print(list_a is list_c)

list_d = list_a.copy()   # a real copy
list_d.append(5)
print(list_a)
print(list_d)
print(list_a is list_d)


# ------------------------------------------------------------
# Checking for None
# ------------------------------------------------------------
print("\n=== Checking for None ===")

def find_name(names, letter):
    for name in names:
        if name.startswith(letter):
            return name
    return None

result = find_name(["Ava", "Ben", "Cara"], "B")
if result is not None:
    print("Found:", result)

result = find_name(["Ava", "Ben", "Cara"], "Z")
if result is None:
    print("No name found")


# ------------------------------------------------------------
# Using id()
# ------------------------------------------------------------
print("\n=== Using id() ===")

x = [10, 20]
y = x
z = [10, 20]

print(id(x) == id(y))
print(id(x) == id(z))
