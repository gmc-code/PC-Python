"""Set Comprehensions: worked examples from the set_comprehensions page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Removing duplicates
# ------------------------------------------------------------
print("\n=== Removing duplicates ===")

nums = [1, 2, 3, 1, 2, 3]
my_set_comprehension = {n for n in nums}
print(my_set_comprehension)


# ------------------------------------------------------------
# Converting and removing duplicates
# ------------------------------------------------------------
print("\n=== Converting and removing duplicates ===")

str_nums = ['2', '2', '3', '3', '3', '6', '6', '7', '7', '8']
num_set = {int(num) for num in str_nums}
print(num_set)


# ------------------------------------------------------------
# Consistent capitalisation
# ------------------------------------------------------------
print("\n=== Consistent capitalisation ===")

names = ['tom', 'ted', 'tony', 'TOM', 'TONY']
names_set = {n.capitalize() for n in names}
print(sorted(names_set))


# ------------------------------------------------------------
# Getting one value from each nested list
# ------------------------------------------------------------
print("\n=== Getting one value from each nested list ===")

xycoords = [[1, 4], [2, 2], [3, 0], [4, 2]]
y_set = {xy[1] for xy in xycoords}
print(y_set)


# ------------------------------------------------------------
# Flattening nested lists
# ------------------------------------------------------------
print("\n=== Flattening nested lists ===")

nums = [[1, 2], [2, 3], [3, 4], [4, 5]]
flat_set = {a for pair in nums for a in pair}
print(flat_set)


# ------------------------------------------------------------
# Getting the first word of each string
# ------------------------------------------------------------
print("\n=== Getting the first word of each string ===")

cars = ['Toyota Prius', 'Mazda CX-5', 'Tesla Model 3', 'Tesla Model Y']
makes = {c.split()[0] for c in cars}
print(sorted(makes))


# ------------------------------------------------------------
# Set comprehension with condition
# ------------------------------------------------------------
print("\n=== Set comprehension with condition ===")

evens = {i for i in range(10) if i % 2 == 0}
print(evens)


# ------------------------------------------------------------
# Initials from two-word names
# ------------------------------------------------------------
print("\n=== Initials from two-word names ===")

names = ['Ava Brown', 'Kai', 'Mia Nguyen', 'Leo Smith', 'Ava Brown']
inits = {n.split()[0][0] + n.split()[1][0] for n in names if len(n.split()) == 2}
print(sorted(inits))


# ------------------------------------------------------------
# Unique long words
# ------------------------------------------------------------
print("\n=== Unique long words ===")

sentence = "The cat sat on the mat while the other cat slept"
long_words = {w.lower() for w in sentence.split() if len(w) > 3}
print(sorted(long_words))


# ------------------------------------------------------------
# Example: Vowels used in a word
# ------------------------------------------------------------
print("\n=== Example: Vowels used in a word ===")

word = "education"
vowels_used = {ch for ch in word if ch in "aeiou"}
print(sorted(vowels_used), len(vowels_used))


# ------------------------------------------------------------
# Example: Different word lengths
# ------------------------------------------------------------
print("\n=== Example: Different word lengths ===")

animals = ["cat", "dog", "emu", "koala", "wombat", "quokka"]
lengths = {len(a) for a in animals}
print(sorted(lengths))


# ------------------------------------------------------------
# Example: Loop vs comprehension
# ------------------------------------------------------------
print("\n=== Example: Loop vs comprehension ===")

marks = [56, 72, 56, 90, 72, 81]

passes_loop = set()
for m in marks:
    if m >= 60:
        passes_loop.add(m)

passes_comp = {m for m in marks if m >= 60}

print(sorted(passes_loop))
print(passes_loop == passes_comp)


# ------------------------------------------------------------
# Example: Combining with set operations
# ------------------------------------------------------------
print("\n=== Example: Combining with set operations ===")

class_a = ["Ava", "Ben", "Cara", "Ben"]
class_b = ["cara", "dev", "AVA"]

a = {n.lower() for n in class_a}
b = {n.lower() for n in class_b}
print("In both classes:", sorted(a & b))
print("Only in class A:", sorted(a - b))
