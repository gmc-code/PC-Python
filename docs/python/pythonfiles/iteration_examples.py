"""Iteration: worked examples from the iteration page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Times table
# ------------------------------------------------------------
print("\n=== Example 1: Times table ===")

number = 7
for i in range(1, 11):
    print(f"{i} x {number} = {i * number}")


# ------------------------------------------------------------
# Example 2: Running total and average
# ------------------------------------------------------------
print("\n=== Example 2: Running total and average ===")

scores = [12, 18, 9, 15]
total = 0
for score in scores:
    total += score
print("Total:", total)
print("Average:", total / len(scores))


# ------------------------------------------------------------
# Example 3: Counting with a condition
# ------------------------------------------------------------
print("\n=== Example 3: Counting with a condition ===")

words = ["apple", "kiwi", "banana", "fig", "cherry"]
long_words = 0
for word in words:
    if len(word) > 4:
        long_words += 1
print("Words longer than 4 letters:", long_words)


# ------------------------------------------------------------
# Example 4: Finding the biggest value
# ------------------------------------------------------------
print("\n=== Example 4: Finding the biggest value ===")

heights = [152, 167, 149, 171, 160]
tallest = heights[0]
for h in heights:
    if h > tallest:
        tallest = h
print("Tallest:", tallest)


# ------------------------------------------------------------
# Example 5: enumerate for position and item
# ------------------------------------------------------------
print("\n=== Example 5: enumerate for position and item ===")

podium = ["Ava", "Ben", "Cara"]
for place, name in enumerate(podium, start=1):
    print(place, name)


# ------------------------------------------------------------
# Example 6: while loop that doubles
# ------------------------------------------------------------
print("\n=== Example 6: while loop that doubles ===")

savings = 1
weeks = 0
while savings < 100:
    savings *= 2
    weeks += 1
print("Weeks:", weeks, "Savings:", savings)


# ------------------------------------------------------------
# Example 7: break and continue
# ------------------------------------------------------------
print("\n=== Example 7: break and continue ===")

for n in range(1, 11):
    if n % 3 == 0:
        continue          # skip multiples of 3
    if n > 8:
        break             # stop completely
    print(n, end=" ")
print()


# ------------------------------------------------------------
# Example 8: Guessing game with while True
# ------------------------------------------------------------
print("\n=== Example 8: Guessing game with while True ===")

secret = 7
guesses = [3, 9, 7, 5]      # pretend these were typed in
tries = 0

while True:
    guess = guesses[tries]
    tries += 1
    if guess == secret:
        print("Got it in", tries, "tries")
        break
    print(guess, "is wrong")


# ------------------------------------------------------------
# Example 9: Nested loops make a pattern
# ------------------------------------------------------------
print("\n=== Example 9: Nested loops make a pattern ===")

for row in range(1, 5):
    line = ""
    for col in range(row):
        line += "*"
    print(line)
