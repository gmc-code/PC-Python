"""Variables: worked examples from the variables page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Variables hold different types
# ------------------------------------------------------------
print("\n=== Example 1: Variables hold different types ===")

name = "Zara"
age = 13
height = 1.58
is_student = True

print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))


# ------------------------------------------------------------
# Example 2: Using variables in a calculation
# ------------------------------------------------------------
print("\n=== Example 2: Using variables in a calculation ===")

price = 4.50
quantity = 3
total = price * quantity
print("Total cost: $", total)


# ------------------------------------------------------------
# Example 3: Tracing a variable as it changes
# ------------------------------------------------------------
print("\n=== Example 3: Tracing a variable as it changes ===")

score = 10
print(score)
score = score + 5
print(score)
score = score * 2
print(score)
score -= 6
print(score)


# ------------------------------------------------------------
# Example 4: Swapping two variables
# ------------------------------------------------------------
print("\n=== Example 4: Swapping two variables ===")

left = "cat"
right = "dog"

# The long way, with a temporary variable
temp = left
left = right
right = temp
print(left, right)

# The Python way
left, right = right, left
print(left, right)


# ------------------------------------------------------------
# Example 5: Constants
# ------------------------------------------------------------
print("\n=== Example 5: Constants ===")

GST_RATE = 0.1
price = 80

gst = price * GST_RATE
print("GST:", gst)
print("Price with GST:", price + gst)
