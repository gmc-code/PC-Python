"""Selection: worked examples from the selection page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Grade calculator
# ------------------------------------------------------------
print("\n=== Example 1: Grade calculator ===")

def get_grade(mark):
    if mark >= 85:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 55:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "E"

for mark in [92, 74, 55, 41, 12]:
    print(mark, get_grade(mark))


# ------------------------------------------------------------
# Example 2: Why elif order matters
# ------------------------------------------------------------
print("\n=== Example 2: Why elif order matters ===")

mark = 90

# Wrong order: the first True test wins
if mark >= 50:
    print("Wrong order says: Pass")
elif mark >= 85:
    print("Wrong order says: Excellent")

# Right order
if mark >= 85:
    print("Right order says: Excellent")
elif mark >= 50:
    print("Right order says: Pass")


# ------------------------------------------------------------
# Example 3: Several separate ifs vs elif
# ------------------------------------------------------------
print("\n=== Example 3: Several separate ifs vs elif ===")

n = 30

print("Separate ifs:")
if n > 10:
    print("  more than 10")
if n > 20:
    print("  more than 20")

print("if / elif:")
if n > 10:
    print("  more than 10")
elif n > 20:
    print("  more than 20")


# ------------------------------------------------------------
# Example 4: Combining conditions
# ------------------------------------------------------------
print("\n=== Example 4: Combining conditions ===")

temperature = 28
is_raining = False

if temperature > 25 and not is_raining:
    print("Beach day!")
elif temperature > 25 and is_raining:
    print("Warm but wet.")
else:
    print("Stay inside.")


# ------------------------------------------------------------
# Example 5: Nested selection
# ------------------------------------------------------------
print("\n=== Example 5: Nested selection ===")

age = 15
has_ticket = True

if has_ticket:
    if age >= 18:
        print("Adult entry")
    else:
        print("Junior entry")
else:
    print("Please buy a ticket")


# ------------------------------------------------------------
# Example 6: Validating a number
# ------------------------------------------------------------
print("\n=== Example 6: Validating a number ===")

for text in ["7", "15", "abc"]:
    if not text.isdigit():
        print(text, "-> not a number")
    elif 1 <= int(text) <= 10:
        print(text, "-> valid")
    else:
        print(text, "-> out of range")


# ------------------------------------------------------------
# Example 7: Conditional expression
# ------------------------------------------------------------
print("\n=== Example 7: Conditional expression ===")

for n in [4, 7]:
    kind = "even" if n % 2 == 0 else "odd"
    print(n, "is", kind)
