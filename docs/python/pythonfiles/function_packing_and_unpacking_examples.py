"""Function Packing And Unpacking: worked examples from the function_packing and_unpacking page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Packing arguments of a function
# ------------------------------------------------------------
print("\n=== Packing arguments of a function ===")

def polygon_perimeter(*args):
    return sum(args)

perimeter = polygon_perimeter(3, 4, 5, 6)
print(perimeter)


# ------------------------------------------------------------
# Packing arguments of a function
# ------------------------------------------------------------
print("\n=== Packing arguments of a function ===")

def show(*args):
    print(args, type(args))

show(1, 2, 3)
show("a")
show()


# ------------------------------------------------------------
# Example: Average of any number of scores
# ------------------------------------------------------------
print("\n=== Example: Average of any number of scores ===")

def average(*scores):
    if len(scores) == 0:
        return 0
    return sum(scores) / len(scores)

print(average(80, 90))
print(average(55, 60, 75, 90))
print(average())


# ------------------------------------------------------------
# Example: Normal parameter plus *args
# ------------------------------------------------------------
print("\n=== Example: Normal parameter plus *args ===")

def greet(greeting, *names):
    for name in names:
        print(greeting, name)

greet("Hello", "Ava", "Ben", "Cara")


# ------------------------------------------------------------
# Unpacking for a function
# ------------------------------------------------------------
print("\n=== Unpacking for a function ===")

def tri_perimeter(a, b, c):
    return a + b + c

sides = [7, 12, 13]
perimeter = tri_perimeter(*sides)
print(perimeter)


# ------------------------------------------------------------
# Example: Unpacking a tuple of sizes
# ------------------------------------------------------------
print("\n=== Example: Unpacking a tuple of sizes ===")

def box_volume(length, width, height):
    return length * width * height

box = (4, 3, 2)
print(box_volume(*box))


# ------------------------------------------------------------
# Combining unpacking and packing for a function
# ------------------------------------------------------------
print("\n=== Combining unpacking and packing for a function ===")

def sum_all(*args):
    result = 0
    for x in args:
        result += x
    return args, result

list1 = [1, 2, 3]
list2 = [4, 5]
list3 = [6, 7, 8, 9]

print(sum_all(*list1, *list2, *list3))


# ------------------------------------------------------------
# Built in functions: unpacking with more than one value
# ------------------------------------------------------------
print("\n=== Built in functions: unpacking with more than one value ===")

vals = (0, 5)
for x in range(*vals):
    print(x, end=", ")


# ------------------------------------------------------------
# Built in functions: unpacking with more than one value
# ------------------------------------------------------------
print("\n=== Built in functions: unpacking with more than one value ===")

vals = (0, 5, 2)
for x in range(*vals):
    print(x, end=", ")


# ------------------------------------------------------------
# Unpacking into print()
# ------------------------------------------------------------
print("\n=== Unpacking into print() ===")

colours = ["red", "green", "blue"]
print(colours)
print(*colours)
print(*colours, sep=" | ")


# ------------------------------------------------------------
# Built in functions: unpacking with just one value
# ------------------------------------------------------------
print("\n=== Built in functions: unpacking with just one value ===")

vals = (5, )
for x in range(*vals):
    print(x, end=", ")
