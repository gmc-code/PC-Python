"""Lists: reversing and sorting, including lists of tuples and lists of lists."""

numbers = [1, 5, -3, 7, -2]

print("--- Reversing ---")
print(list(reversed(numbers)))      # [-2, 7, -3, 5, 1]  (new list)
print(numbers[::-1])                # [-2, 7, -3, 5, 1]  (slice)
print(numbers)                      # original unchanged

print("--- Sorting ---")
print(sorted(numbers))              # [-3, -2, 1, 5, 7]
print(sorted(numbers, reverse=True))  # [7, 5, 1, -2, -3]

animals = ["sheep", "dog", "bear"]
print(sorted(animals))              # ['bear', 'dog', 'sheep']  (alphabetical)
print(sorted(animals, key=len))     # ['dog', 'bear', 'sheep']  (shortest first)

print("--- Lists of tuples ---")
counts = [("sheep", 5), ("dog", 3), ("bear", 4)]
print(list(reversed(counts)))       # [('bear', 4), ('dog', 3), ('sheep', 5)]
print(sorted(counts))               # sorted by the first item (name)


def get_count(pair):
    return pair[1]


print(sorted(counts, key=get_count))  # sorted by the number: dog, bear, sheep

print("--- Lists of lists ---")
items = [["car", 4, 65], ["dog", 2, 30], ["add", 3, 10], ["bee", 1, 24]]
print(list(reversed(items)))
print(sorted(items))                # by the word
for word, a, b in items:
    print(f"{word:<4} {a} {b}")

print("--- Every list method ---")
methods = [name for name in dir(list) if not name.startswith("_")]
print(methods)
# ['append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']
