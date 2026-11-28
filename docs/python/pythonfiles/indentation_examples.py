"""Indentation: worked examples from the indentation page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Inside or after the loop?
# ------------------------------------------------------------
print("\n=== Example 1: Inside or after the loop? ===")

total = 0
for n in [1, 2, 3]:
    total += n
    print("Running total:", total)   # inside: runs 3 times


# ------------------------------------------------------------
# Example 1: Inside or after the loop?
# ------------------------------------------------------------
print("\n=== Example 1: Inside or after the loop? ===")

total = 0
for n in [1, 2, 3]:
    total += n
print("Final total:", total)          # after: runs once


# ------------------------------------------------------------
# Example 2: Nested blocks
# ------------------------------------------------------------
print("\n=== Example 2: Nested blocks ===")

for row in range(1, 4):
    print("Row", row)
    for col in range(1, 4):
        if col == row:
            print("  match at column", col)
print("Finished")


# ------------------------------------------------------------
# Example 3: Indentation in a function
# ------------------------------------------------------------
print("\n=== Example 3: Indentation in a function ===")

def check_age(age):
    if age >= 13:
        message = "teenager"
    else:
        message = "child"
    return message

print(check_age(15))
print(check_age(9))


# ------------------------------------------------------------
# Example 4: A while loop with an if inside
# ------------------------------------------------------------
print("\n=== Example 4: A while loop with an if inside ===")

count = 1
while count <= 6:
    if count % 2 == 0:
        print(count, "is even")
    count += 1
print("Loop over")
