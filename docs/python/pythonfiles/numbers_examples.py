"""Numbers: worked examples from the numbers page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: int and float
# ------------------------------------------------------------
print("\n=== Example 1: int and float ===")

a = 10
b = 4
print(a / b, type(a / b))
print(a // b, type(a // b))
print(a + 0.0)
print(1_000_000 + 1)


# ------------------------------------------------------------
# Example 2: Rounding
# ------------------------------------------------------------
print("\n=== Example 2: Rounding ===")

price = 19.987
print(round(price))
print(round(price, 2))
print(f"${price:.2f}")

print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))


# ------------------------------------------------------------
# Example 3: Using the math module
# ------------------------------------------------------------
print("\n=== Example 3: Using the math module ===")

import math

radius = 3
area = math.pi * radius ** 2
print("Area:", round(area, 2))

print(math.sqrt(81))
print(math.floor(4.8))
print(math.ceil(4.2))


# ------------------------------------------------------------
# Example 4: How many buses?
# ------------------------------------------------------------
print("\n=== Example 4: How many buses? ===")

import math

students = 130
seats_per_bus = 48
buses = math.ceil(students / seats_per_bus)
print("Buses needed:", buses)


# ------------------------------------------------------------
# Example 5: Statistics on a list
# ------------------------------------------------------------
print("\n=== Example 5: Statistics on a list ===")

temps = [22, 25, 19, 30, 27]
print("Highest:", max(temps))
print("Lowest:", min(temps))
print("Total:", sum(temps))
print("Average:", sum(temps) / len(temps))
print("Range:", max(temps) - min(temps))


# ------------------------------------------------------------
# Example 7: Distance between two numbers
# ------------------------------------------------------------
print("\n=== Example 7: Distance between two numbers ===")

guess = 42
secret = 50
difference = abs(guess - secret)
print("You were", difference, "away")
