"""Comments: worked examples from the comments page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: A program with a header comment
# ------------------------------------------------------------
print("\n=== Example 1: A program with a header comment ===")

# Program: Shop total
# Author:  A. Student
# Purpose: Works out the total cost of items in a cart

prices = [3.50, 2.00, 4.25]

# Add up every price in the cart
total = 0
for price in prices:
    total += price

print("Total:", total)  # show the answer to the user


# ------------------------------------------------------------
# Example 2: Comments do not run
# ------------------------------------------------------------
print("\n=== Example 2: Comments do not run ===")

print("Line 1")
# print("Line 2")
print("Line 3")  # print("This is part of the comment")


# ------------------------------------------------------------
# Example 3: A docstring in a function
# ------------------------------------------------------------
print("\n=== Example 3: A docstring in a function ===")

def rectangle_area(length, width):
    """Return the area of a rectangle."""
    return length * width

print(rectangle_area(4, 6))
print(rectangle_area.__doc__)


# ------------------------------------------------------------
# Example 4: Commenting out code while testing
# ------------------------------------------------------------
print("\n=== Example 4: Commenting out code while testing ===")

score = 50
bonus = 20
# score = score + bonus      # bonus turned off while testing
score = score * 2
print(score)
