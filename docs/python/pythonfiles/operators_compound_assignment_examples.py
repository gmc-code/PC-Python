"""Operators Compound Assignment: worked examples from the operators_compound_assignment page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Each operator in action
# ------------------------------------------------------------
print("\n=== Each operator in action ===")

a = 9
b = 2
a += b; print(a); a = 9
a -= b; print(a); a = 9
a *= b; print(a); a = 9
a /= b; print(a); a = 9
a //= b; print(a); a = 9
a %= b; print(a); a = 9
a **= b; print(a); a = 9


# ------------------------------------------------------------
# Counters and totals
# ------------------------------------------------------------
print("\n=== Counters and totals ===")

prices = [4.50, 3.20, 6.00]

total = 0
count = 0
for price in prices:
    total += price
    count += 1

print("Items:", count)
print("Total: $", total)


# ------------------------------------------------------------
# Example: Game score and lives
# ------------------------------------------------------------
print("\n=== Example: Game score and lives ===")

score = 0
lives = 3

score += 100      # collected a coin
score += 250      # beat an enemy
lives -= 1        # hit a spike
score *= 2        # double points bonus

print("Score:", score)
print("Lives:", lives)


# ------------------------------------------------------------
# Example: Countdown
# ------------------------------------------------------------
print("\n=== Example: Countdown ===")

timer = 5
while timer > 0:
    print(timer)
    timer -= 1
print("Lift off!")


# ------------------------------------------------------------
# Example: Doubling
# ------------------------------------------------------------
print("\n=== Example: Doubling ===")

bacteria = 1
for hour in range(5):
    bacteria *= 2
print("Bacteria after 5 hours:", bacteria)


# ------------------------------------------------------------
# += with strings and lists
# ------------------------------------------------------------
print("\n=== += with strings and lists ===")

message = "Hello"
message += " world"
message += "!"
print(message)

stars = ""
for i in range(4):
    stars += "*"
    print(stars)

fruit = ["apple"]
fruit += ["pear", "kiwi"]
print(fruit)
