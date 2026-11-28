"""Dictionary Methods: worked examples from the dictionary_methods page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: keys(), values() and items()
# ------------------------------------------------------------
print("\n=== Example 1: keys(), values() and items() ===")

stock = {"apples": 12, "pears": 5, "plums": 0}

print(list(stock.keys()))
print(list(stock.values()))
print(list(stock.items()))
print("Total fruit:", sum(stock.values()))


# ------------------------------------------------------------
# Example 2: get() with a default
# ------------------------------------------------------------
print("\n=== Example 2: get() with a default ===")

nicknames = {"Robert": "Bob", "Elizabeth": "Liz"}

for name in ["Robert", "Priya"]:
    nick = nicknames.get(name, name)   # use the real name if there is no nickname
    print(name, "->", nick)


# ------------------------------------------------------------
# Example 3: update()
# ------------------------------------------------------------
print("\n=== Example 3: update() ===")

settings = {"volume": 5, "theme": "light"}
settings.update({"theme": "dark", "language": "English"})
print(settings)


# ------------------------------------------------------------
# Example 4: pop() and popitem()
# ------------------------------------------------------------
print("\n=== Example 4: pop() and popitem() ===")

orders = {"A1": "pizza", "A2": "pasta", "A3": "salad"}

served = orders.pop("A1")
print("Served:", served)
print(orders.pop("Z9", "no such order"))

last = orders.popitem()
print("Last order:", last)
print("Left:", orders)


# ------------------------------------------------------------
# Example 5: setdefault() to group items
# ------------------------------------------------------------
print("\n=== Example 5: setdefault() to group items ===")

animals = [("dog", "mammal"), ("frog", "amphibian"), ("cat", "mammal"), ("eagle", "bird")]
groups = {}
for animal, group in animals:
    groups.setdefault(group, []).append(animal)
print(groups)


# ------------------------------------------------------------
# Example 6: Sorting a dictionary for display
# ------------------------------------------------------------
print("\n=== Example 6: Sorting a dictionary for display ===")

scores = {"Cara": 78, "Ava": 92, "Ben": 85}

for name in sorted(scores):
    print(name, scores[name])

winner = max(scores, key=scores.get)
print("Winner:", winner)


# ------------------------------------------------------------
# Example 7: copy() vs sharing
# ------------------------------------------------------------
print("\n=== Example 7: copy() vs sharing ===")

original = {"x": 1}
shared = original
copied = original.copy()

original["x"] = 99
print(shared)
print(copied)
