"""Indentation: each level is 4 spaces.

Lines ending in a colon (:) start a block. The indented lines below belong to it.
"""

# Nested loops make a times table grid
print("--- Times table grid ---")
for i in range(1, 4):               # level 0
    for j in range(1, 4):           # level 1: inside the outer loop
        print(i * j, end=" ")       # level 2: inside the inner loop
    print()                         # level 1: after each row

# Inside the loop vs after the loop
print("--- Inside the loop ---")
total = 0
for n in [1, 2, 3]:
    total += n
    print("Running total:", total)  # indented: runs 3 times

print("--- After the loop ---")
total = 0
for n in [1, 2, 3]:
    total += n
print("Final total:", total)        # not indented: runs once

# if inside a for loop inside a function
print("--- Nested blocks in a function ---")


def describe(numbers):
    for n in numbers:
        if n % 2 == 0:
            print(n, "is even")
        else:
            print(n, "is odd")
    print("Checked", len(numbers), "numbers")


describe([3, 8, 11])
