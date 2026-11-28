"""Operators: worked examples from the operators page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Every kind of operator in one program
# ------------------------------------------------------------
print("\n=== Example 1: Every kind of operator in one program ===")

apples = 17
bags = 5

per_bag = apples // bags          # arithmetic
spare = apples % bags
enough = per_bag >= 3             # comparison
no_spare = spare == 0
happy = enough and not no_spare   # logical
apples -= spare                   # compound assignment
fruit = ["apple", "pear"]
has_pear = "pear" in fruit        # membership

print(per_bag, spare, enough, happy, apples, has_pear)


# ------------------------------------------------------------
# Example 2: Order of operations
# ------------------------------------------------------------
print("\n=== Example 2: Order of operations ===")

print(3 + 4 * 2)
print((3 + 4) * 2)
print(2 ** 3 * 2)
print(20 - 6 / 2)
print(10 > 5 and 2 + 2 == 4)
print(not 5 > 3 or 1 == 1)


# ------------------------------------------------------------
# Example 3: Leap year rule
# ------------------------------------------------------------
print("\n=== Example 3: Leap year rule ===")

for year in [2024, 2025, 1900, 2000]:
    is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    print(year, is_leap)


# ------------------------------------------------------------
# Example 4: Shopping discount
# ------------------------------------------------------------
print("\n=== Example 4: Shopping discount ===")

total = 0
for price in [12.50, 30.00, 8.75]:
    total += price

is_member = True
if total >= 50 or is_member:
    total *= 0.9                 # 10% off
print(f"Pay ${total:.2f}")


# ------------------------------------------------------------
# Example 5: Digits of a number
# ------------------------------------------------------------
print("\n=== Example 5: Digits of a number ===")

number = 357
hundreds = number // 100
tens = number // 10 % 10
ones = number % 10
print(hundreds, tens, ones)
print("Digit sum:", hundreds + tens + ones)
