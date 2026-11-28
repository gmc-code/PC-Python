"""Text Files: worked examples from the text_files page.

Run this file and compare the output with the page.
The examples use paths like files/months.csv, so run it from the python_files
folder (the folder that contains the files folder).
"""

# ------------------------------------------------------------
# Example 1: Three ways to read the same file
# ------------------------------------------------------------
print("\n=== Example 1: Three ways to read the same file ===")

path = "files/12days.txt"

with open(path, "r", encoding="utf-8") as f:
    whole = f.read()
print(len(whole), "characters")

with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()
print(lines[:2])

with open(path, "r", encoding="utf-8") as f:
    clean = f.read().splitlines()
print(clean[:2])


# ------------------------------------------------------------
# Example 2: Processing each line
# ------------------------------------------------------------
print("\n=== Example 2: Processing each line ===")

total_gifts = 0
with open("files/12days.txt", "r", encoding="utf-8") as f:
    for line in f:
        number, gift = line.strip().split(" ", 1)
        total_gifts += int(number)
        if int(number) % 4 == 0:
            print(f"Day {number}: {gift}")
print("Gifts on day 12 alone:", total_gifts)


# ------------------------------------------------------------
# Example 3: Searching a file
# ------------------------------------------------------------
print("\n=== Example 3: Searching a file ===")

word = "a-"
with open("files/12days.txt", "r", encoding="utf-8") as f:
    matches = [line.strip() for line in f if word in line]
print(f"Lines containing {word!r}:")
for m in matches:
    print(" ", m)


# ------------------------------------------------------------
# Example 4: Writing a list of lines
# ------------------------------------------------------------
print("\n=== Example 4: Writing a list of lines ===")

scores = [("Ava", 88), ("Ben", 72), ("Cara", 95)]

with open("files/scores.txt", "w", encoding="utf-8") as f:
    for name, score in scores:
        f.write(f"{name},{score}\n")

with open("files/scores.txt", "r", encoding="utf-8") as f:
    print(f.read())


# ------------------------------------------------------------
# Example 5: Reading numbers back in
# ------------------------------------------------------------
print("\n=== Example 5: Reading numbers back in ===")

with open("files/numbers.txt", "w", encoding="utf-8") as f:
    f.write("12\n7\n30\n5\n")

with open("files/numbers.txt", "r", encoding="utf-8") as f:
    numbers = [int(line) for line in f]

print(numbers)
print("Total:", sum(numbers), "Average:", sum(numbers) / len(numbers))


# ------------------------------------------------------------
# Example 6: Appending to a log
# ------------------------------------------------------------
print("\n=== Example 6: Appending to a log ===")

with open("files/log.txt", "w", encoding="utf-8") as f:
    f.write("Program started\n")

for event in ["Level 1 complete", "Level 2 complete"]:
    with open("files/log.txt", "a", encoding="utf-8") as f:
        f.write(event + "\n")

with open("files/log.txt", "r", encoding="utf-8") as f:
    print(f.read(), end="")


# ------------------------------------------------------------
# Example 7: Handling a missing file
# ------------------------------------------------------------
print("\n=== Example 7: Handling a missing file ===")

import os

path = "files/high_score.txt"
if os.path.exists(path):
    with open(path) as f:
        high = int(f.read())
else:
    high = 0
print("High score:", high)

try:
    with open("files/missing.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("missing.txt was not found")


# ------------------------------------------------------------
# Example 8: Saving and loading a high score
# ------------------------------------------------------------
print("\n=== Example 8: Saving and loading a high score ===")

def save_high_score(score):
    with open("files/high_score.txt", "w") as f:
        f.write(str(score))

def load_high_score():
    try:
        with open("files/high_score.txt") as f:
            return int(f.read())
    except (FileNotFoundError, ValueError):
        return 0

print(load_high_score())
save_high_score(420)
print(load_high_score())
