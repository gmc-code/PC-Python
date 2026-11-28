"""List Comprehensions: worked examples from the list_comprehensions page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Converting text to numbers
# ------------------------------------------------------------
print("\n=== Example 1: Converting text to numbers ===")

typed = "12 7 30 5"
numbers = [int(t) for t in typed.split()]
print(numbers)
print("Total:", sum(numbers))


# ------------------------------------------------------------
# Example 2: Changing strings
# ------------------------------------------------------------
print("\n=== Example 2: Changing strings ===")

names = ["  ava ", "BEN", "cara  "]
clean = [n.strip().capitalize() for n in names]
print(clean)

initials = [n[0] for n in clean]
print(initials)


# ------------------------------------------------------------
# Example 3: Filtering with a condition
# ------------------------------------------------------------
print("\n=== Example 3: Filtering with a condition ===")

marks = [45, 82, 67, 39, 90, 58]
passed = [m for m in marks if m >= 50]
high = [m for m in marks if m >= 80]
print(passed)
print(high)
print(f"{len(passed)} of {len(marks)} passed")


# ------------------------------------------------------------
# Example 4: if-else to choose each value
# ------------------------------------------------------------
print("\n=== Example 4: if-else to choose each value ===")

marks = [45, 82, 67, 39]
results = ["Pass" if m >= 50 else "Fail" for m in marks]
print(results)

temps = [12, 25, 31, 18]
labels = ["hot" if t >= 30 else "warm" if t >= 20 else "cool" for t in temps]
print(labels)


# ------------------------------------------------------------
# Example 5: Words with a letter
# ------------------------------------------------------------
print("\n=== Example 5: Words with a letter ===")

animals = ["koala", "emu", "wombat", "kangaroo", "echidna"]
with_k = [a for a in animals if "k" in a]
long_names = [a.upper() for a in animals if len(a) > 5]
print(with_k)
print(long_names)


# ------------------------------------------------------------
# Example 6: Flattening a list of lists
# ------------------------------------------------------------
print("\n=== Example 6: Flattening a list of lists ===")

groups = [["Ava", "Ben"], ["Cara"], ["Dev", "Eli", "Fay"]]
everyone = [name for group in groups for name in group]
print(everyone)


# ------------------------------------------------------------
# Example 7: Making a times table grid
# ------------------------------------------------------------
print("\n=== Example 7: Making a times table grid ===")

table = [[row * col for col in range(1, 5)] for row in range(1, 5)]
for row in table:
    print(row)


# ------------------------------------------------------------
# Example 8: Loop and comprehension side by side
# ------------------------------------------------------------
print("\n=== Example 8: Loop and comprehension side by side ===")

words = ["sun", "moon", "star", "sky"]

lengths_loop = []
for w in words:
    if w.startswith("s"):
        lengths_loop.append(len(w))

lengths_comp = [len(w) for w in words if w.startswith("s")]

print(lengths_loop)
print(lengths_comp)


# ------------------------------------------------------------
# Example 9: Using enumerate and zip
# ------------------------------------------------------------
print("\n=== Example 9: Using enumerate and zip ===")

names = ["Ava", "Ben", "Cara"]
scores = [88, 72, 95]

report = [f"{n}: {s}" for n, s in zip(names, scores)]
numbered = [f"{i}. {n}" for i, n in enumerate(names, 1)]
print(report)
print(numbered)
