"""Operators Boolean: worked examples from the operators_boolean page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# True and False as numbers
# ------------------------------------------------------------
print("\n=== True and False as numbers ===")

print(int(True))
print(1 + True)
print(int(False))
print(1 + False)

# Counting how many answers were correct
results = [True, False, True, True]
print("Correct:", sum(results))


# ------------------------------------------------------------
# Truthy and falsy values
# ------------------------------------------------------------
print("\n=== Truthy and falsy values ===")

# These all print False
print(bool(False))
print(bool(None))
print(bool(0))
print(bool(""))
print(bool(()))
print(bool([]))
print(bool({}))


# ------------------------------------------------------------
# Truthy and falsy values
# ------------------------------------------------------------
print("\n=== Truthy and falsy values ===")

# These all print True
print(bool(1))
print(bool(" "))
print(bool("False"))
print(bool([2]))
print(bool({3}))


# ------------------------------------------------------------
# Example: Checking for empty input
# ------------------------------------------------------------
print("\n=== Example: Checking for empty input ===")

for name in ["Mia", ""]:
    if name:
        print("Hello", name)
    else:
        print("You didn't type a name!")


# ------------------------------------------------------------
# Boolean variables (flags)
# ------------------------------------------------------------
print("\n=== Boolean variables (flags) ===")

numbers = [4, 9, 15, 2]
found_big = False

for n in numbers:
    if n > 10:
        found_big = True

if found_big:
    print("There is a number bigger than 10")


# ------------------------------------------------------------
# Using Boolean operations
# ------------------------------------------------------------
print("\n=== Using Boolean operations ===")

is_condition1 = True
is_condition2 = False
if is_condition1 or is_condition2:
    if is_condition1 and is_condition2:
        my_val = 1
    elif is_condition1 and not is_condition2:
        my_val = 2
    else:
        my_val = 3
else:
    my_val = 4
print(my_val)
