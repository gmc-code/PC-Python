"""Multiple Assignment: worked examples from the multiple_assignment page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Several values at once
# ------------------------------------------------------------
print("\n=== Example 1: Several values at once ===")

name, age, year_level = "Noah", 13, 8
print(name)
print(age)
print(year_level)


# ------------------------------------------------------------
# Example 2: The same value for several variables
# ------------------------------------------------------------
print("\n=== Example 2: The same value for several variables ===")

red_score = blue_score = green_score = 0
blue_score += 5
print(red_score, blue_score, green_score)


# ------------------------------------------------------------
# Example 3: Swapping
# ------------------------------------------------------------
print("\n=== Example 3: Swapping ===")

left = "rock"
right = "paper"
left, right = right, left
print(left, right)


# ------------------------------------------------------------
# Example 4: Fibonacci numbers
# ------------------------------------------------------------
print("\n=== Example 4: Fibonacci numbers ===")

a, b = 0, 1
for _ in range(10):
    print(a, end=" ")
    a, b = b, a + b
print()


# ------------------------------------------------------------
# Example 5: Unpacking a list and a string
# ------------------------------------------------------------
print("\n=== Example 5: Unpacking a list and a string ===")

dob = [14, 3, 2012]
day, month, year = dob
print(f"Born on day {day} of month {month} in {year}")

first, middle, last = "Joe"
print(first, middle, last)


# ------------------------------------------------------------
# Example 6: Catching values returned from a function
# ------------------------------------------------------------
print("\n=== Example 6: Catching values returned from a function ===")

def divide(a, b):
    return a // b, a % b

whole, remainder = divide(23, 5)
print(whole, "remainder", remainder)


# ------------------------------------------------------------
# Example 7: Sharing trap with lists
# ------------------------------------------------------------
print("\n=== Example 7: Sharing trap with lists ===")

team_a = team_b = []          # one list, two names
team_a.append("Ava")
print(team_b)

team_c, team_d = [], []       # two separate lists
team_c.append("Ben")
print(team_d)


# ------------------------------------------------------------
# Example 8: Wrong number of values
# ------------------------------------------------------------
print("\n=== Example 8: Wrong number of values ===")

try:
    x, y = 1, 2, 3
except ValueError as error:
    print("Error:", error)
