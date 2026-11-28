"""Operators Comparison: worked examples from the operators_comparison page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Comparing numbers
# ------------------------------------------------------------
print("\n=== Comparing numbers ===")

a = 7
b = 3
print(f'{a} == {b} is {a == b}')
print(f'{a} != {b} is {a != b}')
print(f'{a} > {b} is {a > b}')
print(f'{a} < {b} is {a < b}')
print(f'{a} >= {b} is {a >= b}')
print(f'{a} <= {b} is {a <= b}')


# ------------------------------------------------------------
# Example: Pass or fail
# ------------------------------------------------------------
print("\n=== Example: Pass or fail ===")

score = 48
pass_mark = 50

passed = score >= pass_mark
print("Passed:", passed)

if score >= pass_mark:
    print("Well done!")
else:
    print("You needed", pass_mark - score, "more marks.")


# ------------------------------------------------------------
# Example: Integers and floats can be compared
# ------------------------------------------------------------
print("\n=== Example: Integers and floats can be compared ===")

print(5 == 5.0)
print(0.5 < 1)
print(10 / 2 == 5)


# ------------------------------------------------------------
# Chained comparisons
# ------------------------------------------------------------
print("\n=== Chained comparisons ===")

temperature = 23

print(18 <= temperature <= 25)   # comfortable range?
print(0 < temperature < 10)

age = 14
if 12 <= age <= 15:
    print("Junior school student")


# ------------------------------------------------------------
# Comparing strings
# ------------------------------------------------------------
print("\n=== Comparing strings ===")

password = "Python123"

print(password == "Python123")
print(password == "python123")    # capital P matters
print("cat" != "dog")


# ------------------------------------------------------------
# Comparing strings
# ------------------------------------------------------------
print("\n=== Comparing strings ===")

answer = "YES"
print(answer == "yes")
print(answer.lower() == "yes")


# ------------------------------------------------------------
# Comparing strings
# ------------------------------------------------------------
print("\n=== Comparing strings ===")

print("apple" < "banana")
print("Zebra" < "apple")
print("cat" < "catch")


# ------------------------------------------------------------
# Comparing strings
# ------------------------------------------------------------
print("\n=== Comparing strings ===")

user_input = "5"     # input() always gives a string
print(user_input == 5)
print(int(user_input) == 5)
