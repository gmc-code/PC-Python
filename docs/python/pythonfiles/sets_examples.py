"""Sets: worked examples from the sets page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Removing duplicates
# ------------------------------------------------------------
print("\n=== Example 1: Removing duplicates ===")

votes = ["pizza", "tacos", "pizza", "sushi", "tacos", "pizza"]
choices = set(votes)
print("Different choices:", len(choices))
print(sorted(choices))


# ------------------------------------------------------------
# Example 2: Adding and removing
# ------------------------------------------------------------
print("\n=== Example 2: Adding and removing ===")

badges = {"bronze"}
badges.add("silver")
badges.add("bronze")          # already there, so nothing changes
badges.update(["gold", "star"])
badges.discard("platinum")    # not there, but no error
badges.remove("star")
print(sorted(badges))
print(len(badges))


# ------------------------------------------------------------
# Example 3: Union, intersection and difference
# ------------------------------------------------------------
print("\n=== Example 3: Union, intersection and difference ===")

soccer = {"Ava", "Ben", "Cara", "Dev"}
netball = {"Cara", "Eli", "Ava"}

print("Plays either:", sorted(soccer | netball))
print("Plays both:", sorted(soccer & netball))
print("Only soccer:", sorted(soccer - netball))
print("Only one sport:", sorted(soccer ^ netball))


# ------------------------------------------------------------
# Example 4: Letters in common
# ------------------------------------------------------------
print("\n=== Example 4: Letters in common ===")

word1 = set("python")
word2 = set("typing")
print(sorted(word1 & word2))


# ------------------------------------------------------------
# Example 5: Checking attendance
# ------------------------------------------------------------
print("\n=== Example 5: Checking attendance ===")

class_list = {"Ava", "Ben", "Cara", "Dev"}
present = {"Ben", "Dev"}

absent = class_list - present
print("Absent:", sorted(absent))
print("Everyone here?", present == class_list)


# ------------------------------------------------------------
# Example 6: Unique words in a sentence
# ------------------------------------------------------------
print("\n=== Example 6: Unique words in a sentence ===")

sentence = "the cat and the dog and the bird"
words = sentence.split()
unique = set(words)
print(len(words), "words,", len(unique), "unique")
