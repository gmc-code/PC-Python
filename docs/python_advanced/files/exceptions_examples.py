"""Exceptions: worked examples from the exceptions page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Catching invalid input
# ------------------------------------------------------------
print("\n=== Catching invalid input ===")

for text in ["42", "forty-two", "3.5"]:
    try:
        number = int(text)
        print(text, "->", number)
    except ValueError:
        print(text, "-> not a whole number")


# ------------------------------------------------------------
# Keep asking until the input is valid
# ------------------------------------------------------------
print("\n=== Keep asking until the input is valid ===")

typed = ["", "thirteen", "13"]
for attempt in typed:
    try:
        age = int(attempt)
        print("Accepted:", age)
        break
    except ValueError:
        print(repr(attempt), "is not valid, try again")


# ------------------------------------------------------------
# Division by zero
# ------------------------------------------------------------
print("\n=== Division by zero ===")

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        return None

print(safe_divide(10, 4))
print(safe_divide(10, 0))


# ------------------------------------------------------------
# Several except blocks, else and finally
# ------------------------------------------------------------
print("\n=== Several except blocks, else and finally ===")

def share_lollies(lollies_text, people_text):
    try:
        lollies = int(lollies_text)
        people = int(people_text)
        each = lollies // people
    except ValueError:
        print("  Both values must be whole numbers.")
    except ZeroDivisionError:
        print("  You need at least one person.")
    else:
        print(f"  Each person gets {each} lollies.")
    finally:
        print("  (finished checking)")

for test in [("20", "4"), ("20", "zero"), ("20", "0")]:
    print("Input:", test)
    share_lollies(*test)


# ------------------------------------------------------------
# Missing keys, indexes and files
# ------------------------------------------------------------
print("\n=== Missing keys, indexes and files ===")

stock = {"apples": 5}
try:
    print(stock["pears"])
except KeyError as error:
    print("No such item:", error)

marks = [70, 85]
try:
    print(marks[5])
except IndexError:
    print("There is no mark at position 5")

try:
    with open("does_not_exist.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("File doesn't exist, creating a new one would be the next step.")


# ------------------------------------------------------------
# Raising your own errors
# ------------------------------------------------------------
print("\n=== Raising your own errors ===")

def set_age(age):
    if age < 0 or age > 120:
        raise ValueError(f"{age} is not a realistic age")
    return age

for value in [15, -3]:
    try:
        print("Age set to", set_age(value))
    except ValueError as error:
        print("Error:", error)


# ------------------------------------------------------------
# Failing silently (and why to avoid it)
# ------------------------------------------------------------
print("\n=== Failing silently (and why to avoid it) ===")

values = ["4", "x", "6"]
total = 0
for v in values:
    try:
        total += int(v)
    except ValueError:
        pass                  # silently skips "x"
print("Total:", total)
