"""Tuples: ordered collections that cannot be changed."""

print("--- Making tuples ---")
point = (3, 7)
colours = ("red", "green", "blue")
single = (5,)                       # one item needs a comma
not_a_tuple = (5)                   # just the number 5
print(point, colours, single)
print(type(single), type(not_a_tuple))

print("--- Reading ---")
print(colours[0])                   # red
print(colours[-1])                  # blue
print(colours[0:2])                 # ('red', 'green')
print(len(colours))                 # 3
print("green" in colours)           # True
print((1, 2, 2, 3).count(2))        # 2
print(colours.index("blue"))        # 2

print("--- Tuples cannot be changed ---")
try:
    colours[0] = "pink"
except TypeError as error:
    print("TypeError:", error)

# Make a new tuple instead
colours = ("pink",) + colours[1:]
print(colours)

# Or convert to a list, change it, and convert back
temp = list(colours)
temp.append("yellow")
colours = tuple(temp)
print(colours)

print("--- Unpacking ---")
x, y = point
print("x =", x, "y =", y)


def min_max(numbers):
    return min(numbers), max(numbers)   # returns a tuple


low, high = min_max([7, 3, 9, 1])
print("Lowest:", low, "Highest:", high)

print("--- Lists of tuples ---")
counts = [("sheep", 5), ("dog", 3), ("bear", 4)]
for animal, number in counts:
    print(f"{animal:<6}{number}")
print(list(reversed(counts)))       # [('bear', 4), ('dog', 3), ('sheep', 5)]

print("--- Sorting returns a list ---")
shapes = {"y": "triangle", "x": "square", "z": "pentagon"}
print(sorted(shapes))               # ['x', 'y', 'z']  (sorted keys)
print(sorted((5, 1, 3)))            # [1, 3, 5]  (a list, not a tuple)
print(tuple(sorted((5, 1, 3))))     # (1, 3, 5)
