"""Operators Membership: worked examples from the operators_membership page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Membership in strings
# ------------------------------------------------------------
print("\n=== Membership in strings ===")

a = 'o'
b = 'John'
print(f'{a} in {b} is {a in b}')
print(f'{a} not in {b} is {a not in b}')

sentence = "The quick brown fox"
print("quick" in sentence)
print("Quick" in sentence)     # capitals matter
print("dog" not in sentence)


# ------------------------------------------------------------
# Example: Is it a vowel?
# ------------------------------------------------------------
print("\n=== Example: Is it a vowel? ===")

vowels = "aeiou"
for letter in "python":
    if letter in vowels:
        print(letter, "is a vowel")


# ------------------------------------------------------------
# Example: Count vowels in a word
# ------------------------------------------------------------
print("\n=== Example: Count vowels in a word ===")

word = "education"
count = 0
for letter in word:
    if letter in "aeiou":
        count += 1
print("Vowels:", count)


# ------------------------------------------------------------
# Membership in lists and tuples
# ------------------------------------------------------------
print("\n=== Membership in lists and tuples ===")

x = 7
value_list = [1, 2, 3, 4]

print(x in value_list)
print(x not in value_list)

colours = ("red", "green", "blue")
print("green" in colours)


# ------------------------------------------------------------
# Example: Checking a guess
# ------------------------------------------------------------
print("\n=== Example: Checking a guess ===")

secret_numbers = [3, 7, 12]
guess = 7

if guess in secret_numbers:
    print("You found a secret number!")
else:
    print("Not this time.")


# ------------------------------------------------------------
# Example: Only add if not already there
# ------------------------------------------------------------
print("\n=== Example: Only add if not already there ===")

names = ["Ava", "Ben"]
for new_name in ["Ben", "Cara", "Ava", "Dev"]:
    if new_name not in names:
        names.append(new_name)
print(names)


# ------------------------------------------------------------
# Membership in dictionaries
# ------------------------------------------------------------
print("\n=== Membership in dictionaries ===")

stock = {"apples": 12, "pears": 0}

print("apples" in stock)
print(12 in stock)               # 12 is a value, not a key
print(12 in stock.values())      # check values like this

fruit = "bananas"
if fruit not in stock:
    print(fruit, "is not sold here")


# ------------------------------------------------------------
# Membership in dictionaries
# ------------------------------------------------------------
print("\n=== Membership in dictionaries ===")

print("cat" in "concatenate")
print("cat" in ["concatenate"])
