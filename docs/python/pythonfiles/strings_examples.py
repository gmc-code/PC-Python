"""Strings: worked examples from the strings page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Indexing and slicing
# ------------------------------------------------------------
print("\n=== Example 1: Indexing and slicing ===")

word = "python"

print(word[0])
print(word[-1])
print(word[1:4])
print(word[:3])
print(word[3:])
print(word[::-1])
print(len(word))


# ------------------------------------------------------------
# Example 2: Making initials
# ------------------------------------------------------------
print("\n=== Example 2: Making initials ===")

first_name = "Mia"
last_name = "Nguyen"

initials = first_name[0] + last_name[0]
print(initials)
print(first_name + " " + last_name)


# ------------------------------------------------------------
# Example 3: Cleaning up user input
# ------------------------------------------------------------
print("\n=== Example 3: Cleaning up user input ===")

answer = "  YES  "
clean = answer.strip().lower()
print("[" + clean + "]")

if clean == "yes":
    print("You said yes!")


# ------------------------------------------------------------
# Example 4: Counting and finding
# ------------------------------------------------------------
print("\n=== Example 4: Counting and finding ===")

sentence = "the cat sat on the mat"

print(sentence.count("at"))
print(sentence.find("sat"))
print(sentence.find("dog"))
print(sentence.replace("cat", "dog"))
print(sentence.upper())


# ------------------------------------------------------------
# Example 5: Splitting and joining
# ------------------------------------------------------------
print("\n=== Example 5: Splitting and joining ===")

sentence = "Python is really fun"
words = sentence.split()
print(words)
print("Number of words:", len(words))

joined = "-".join(words)
print(joined)


# ------------------------------------------------------------
# Example 6: Looping over a string
# ------------------------------------------------------------
print("\n=== Example 6: Looping over a string ===")

word = "banana"
for letter in word:
    print(letter, end=" ")
print()

vowels = 0
for letter in word:
    if letter in "aeiou":
        vowels += 1
print("Vowels:", vowels)


# ------------------------------------------------------------
# Example 7: Checking for a palindrome
# ------------------------------------------------------------
print("\n=== Example 7: Checking for a palindrome ===")

for word in ["racecar", "level", "python"]:
    if word == word[::-1]:
        print(word, "is a palindrome")
    else:
        print(word, "is not a palindrome")


# ------------------------------------------------------------
# Example 8: Joining text and numbers
# ------------------------------------------------------------
print("\n=== Example 8: Joining text and numbers ===")

age = 13
print("I am " + str(age) + " years old")
print(f"I am {age} years old")
print("I am", age, "years old")
