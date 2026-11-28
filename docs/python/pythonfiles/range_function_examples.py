"""Range Function: worked examples from the range_function page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Seeing what a range contains
# ------------------------------------------------------------
print("\n=== Example 1: Seeing what a range contains ===")

print(list(range(5)))
print(list(range(3, 8)))
print(list(range(1, 20, 4)))
print(list(range(9, 0, -2)))
print(list(range(5, 1)))


# ------------------------------------------------------------
# Example 2: Counting from 1 to 10
# ------------------------------------------------------------
print("\n=== Example 2: Counting from 1 to 10 ===")

for n in range(1, 11):
    print(n, end=" ")
print()


# ------------------------------------------------------------
# Example 3: Countdown
# ------------------------------------------------------------
print("\n=== Example 3: Countdown ===")

for seconds in range(5, 0, -1):
    print(seconds)
print("Blast off!")


# ------------------------------------------------------------
# Example 4: Square numbers
# ------------------------------------------------------------
print("\n=== Example 4: Square numbers ===")

for n in range(1, 6):
    print(n, "squared is", n ** 2)


# ------------------------------------------------------------
# Example 5: Using range with list indexes
# ------------------------------------------------------------
print("\n=== Example 5: Using range with list indexes ===")

planets = ["Mercury", "Venus", "Earth", "Mars"]
for i in range(len(planets)):
    print(i, planets[i])


# ------------------------------------------------------------
# Example 6: Adding up 1 to 100
# ------------------------------------------------------------
print("\n=== Example 6: Adding up 1 to 100 ===")

total = 0
for n in range(1, 101):
    total += n
print(total)
print(sum(range(1, 101)))


# ------------------------------------------------------------
# Example 7: Repeat without using the counter
# ------------------------------------------------------------
print("\n=== Example 7: Repeat without using the counter ===")

for _ in range(3):
    print("Hip hip hooray!")
