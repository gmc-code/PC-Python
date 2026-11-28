"""Python Intro: worked examples from the python_intro page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Printing
# ------------------------------------------------------------
print("\n=== Printing ===")

print("Hello, world!")
print("I am learning Python.")
print(5 + 3)
print("5 + 3")


# ------------------------------------------------------------
# Variables
# ------------------------------------------------------------
print("\n=== Variables ===")

name = "Sam"
age = 13
print(name, "is", age, "years old.")
print("Next year", name, "will be", age + 1)


# ------------------------------------------------------------
# Making a decision
# ------------------------------------------------------------
print("\n=== Making a decision ===")

temperature = 31
if temperature > 30:
    print("It's a hot day. Wear a hat!")
else:
    print("Enjoy the weather.")


# ------------------------------------------------------------
# Repeating
# ------------------------------------------------------------
print("\n=== Repeating ===")

for count in range(3):
    print("Python is fun!")
