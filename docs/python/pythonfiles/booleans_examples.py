"""Booleans: worked examples from the booleans page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Storing a comparison in a variable
# ------------------------------------------------------------
print("\n=== Example 1: Storing a comparison in a variable ===")

age = 14
is_teenager = age >= 13 and age <= 19
can_vote = age >= 18

print("Teenager:", is_teenager)
print("Can vote:", can_vote)


# ------------------------------------------------------------
# Example 2: A flag that remembers if something happened
# ------------------------------------------------------------
print("\n=== Example 2: A flag that remembers if something happened ===")

marks = [67, 45, 88, 52]
anyone_failed = False

for mark in marks:
    if mark < 50:
        anyone_failed = True

print("Anyone failed:", anyone_failed)


# ------------------------------------------------------------
# Example 3: Counting True values
# ------------------------------------------------------------
print("\n=== Example 3: Counting True values ===")

answers = [True, True, False, True, False]
print("Correct answers:", sum(answers))
print("Out of:", len(answers))


# ------------------------------------------------------------
# Example 4: Checking for empty input
# ------------------------------------------------------------
print("\n=== Example 4: Checking for empty input ===")

for name in ["Lily", ""]:
    if name:
        print("Hello,", name)
    else:
        print("Please enter a name.")


# ------------------------------------------------------------
# Example 5: A function that returns a Boolean
# ------------------------------------------------------------
print("\n=== Example 5: A function that returns a Boolean ===")

def is_even(number):
    return number % 2 == 0

print(is_even(10))
print(is_even(7))

for n in range(1, 6):
    if is_even(n):
        print(n, "is even")


# ------------------------------------------------------------
# Example 6: Using not in a while loop
# ------------------------------------------------------------
print("\n=== Example 6: Using not in a while loop ===")

found = False
numbers = [3, 8, 12, 5]
position = 0

while not found:
    if numbers[position] > 10:
        found = True
    else:
        position += 1

print("First number over 10 is at position", position)
