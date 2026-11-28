"""Functions: worked examples from the functions page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: A function with no parameters
# ------------------------------------------------------------
print("\n=== Example 1: A function with no parameters ===")

def draw_line():
    print("-" * 20)

draw_line()
print("Weekly report")
draw_line()


# ------------------------------------------------------------
# Example 2: Parameters and return
# ------------------------------------------------------------
print("\n=== Example 2: Parameters and return ===")

def rectangle_area(length, width):
    """Return the area of a rectangle."""
    return length * width

a = rectangle_area(5, 3)
b = rectangle_area(2, 10)
print(a, b, a + b)


# ------------------------------------------------------------
# Example 3: print vs return
# ------------------------------------------------------------
print("\n=== Example 3: print vs return ===")

def double_print(n):
    print(n * 2)

def double_return(n):
    return n * 2

x = double_print(4)       # shows 8, but x gets None
y = double_return(4)      # shows nothing, y gets 8
print("x is", x)
print("y is", y)


# ------------------------------------------------------------
# Example 4: Converting temperatures
# ------------------------------------------------------------
print("\n=== Example 4: Converting temperatures ===")

def c_to_f(celsius):
    return celsius * 9 / 5 + 32

for c in [0, 25, 100]:
    print(f"{c} C = {c_to_f(c)} F")


# ------------------------------------------------------------
# Example 5: A function that returns True or False
# ------------------------------------------------------------
print("\n=== Example 5: A function that returns True or False ===")

def is_valid_age(age):
    return 0 < age < 120

print(is_valid_age(13))
print(is_valid_age(-5))


# ------------------------------------------------------------
# Example 6: Default and keyword arguments
# ------------------------------------------------------------
print("\n=== Example 6: Default and keyword arguments ===")

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ava"))
print(greet("Ben", "G'day"))
print(greet(greeting="Hi", name="Cara"))


# ------------------------------------------------------------
# Example 7: Returning more than one value
# ------------------------------------------------------------
print("\n=== Example 7: Returning more than one value ===")

def stats(numbers):
    average = sum(numbers) / len(numbers)
    return min(numbers), max(numbers), average

low, high, avg = stats([4, 9, 2, 7])
print(low, high, avg)


# ------------------------------------------------------------
# Example 8: Functions calling functions
# ------------------------------------------------------------
print("\n=== Example 8: Functions calling functions ===")

def square(n):
    return n * n

def sum_of_squares(a, b):
    return square(a) + square(b)

print(sum_of_squares(3, 4))


# ------------------------------------------------------------
# Example 9: Local variables stay inside
# ------------------------------------------------------------
print("\n=== Example 9: Local variables stay inside ===")

def make_total():
    total = 100           # local: only exists in here
    return total

total = 5                 # a different, global variable
result = make_total()
print(result, total)
