"""Operators Logical: worked examples from the operators_logical page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Using and
# ------------------------------------------------------------
print("\n=== Using and ===")

age = 15
has_ticket = True

can_enter = age >= 12 and has_ticket
print("Can enter:", can_enter)

# Both parts must be True
print(True and True)
print(True and False)


# ------------------------------------------------------------
# Example: Checking a range
# ------------------------------------------------------------
print("\n=== Example: Checking a range ===")

mark = 75
if mark >= 70 and mark < 85:
    print("Grade B")


# ------------------------------------------------------------
# Using or
# ------------------------------------------------------------
print("\n=== Using or ===")

day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"
print("Weekend:", is_weekend)

print(False or True)
print(False or False)


# ------------------------------------------------------------
# Using not
# ------------------------------------------------------------
print("\n=== Using not ===")

is_raining = False

if not is_raining:
    print("Let's go outside!")

level = 2
print(not level == 1)
print(not (level > 1))


# ------------------------------------------------------------
# Combining operators
# ------------------------------------------------------------
print("\n=== Combining operators ===")

score = 40
user = "Anne"
level = 2

print(score > 10 and user == "Anne")
print(score > 10 or level == 3)
print(not (level == 1))
print((score > 50 or level == 2) and user == "Anne")


# ------------------------------------------------------------
# Example: Login check
# ------------------------------------------------------------
print("\n=== Example: Login check ===")

username = "admin"
password = "pa55word"
locked = False

if username == "admin" and password == "pa55word" and not locked:
    print("Welcome back!")
else:
    print("Login failed.")


# ------------------------------------------------------------
# Example: Validating input
# ------------------------------------------------------------
print("\n=== Example: Validating input ===")

for guess in [0, 4, 11]:
    if guess < 1 or guess > 10:
        print(guess, "is out of range")
    else:
        print(guess, "is OK")
