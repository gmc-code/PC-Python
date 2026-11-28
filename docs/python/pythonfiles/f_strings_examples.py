"""F Strings: worked examples from the f_strings page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: f-strings vs joining with +
# ------------------------------------------------------------
print("\n=== Example 1: f-strings vs joining with + ===")

name = "Leo"
age = 13

print("My name is " + name + " and I am " + str(age) + ".")
print(f"My name is {name} and I am {age}.")


# ------------------------------------------------------------
# Example 2: Doing maths inside the brackets
# ------------------------------------------------------------
print("\n=== Example 2: Doing maths inside the brackets ===")

length = 7
width = 3
print(f"A {length} by {width} rectangle has area {length * width}.")
print(f"Next year you will be {13 + 1}.")


# ------------------------------------------------------------
# Example 3: Money
# ------------------------------------------------------------
print("\n=== Example 3: Money ===")

items = 3
price = 2.5
total = items * price
print(f"{items} items at ${price:.2f} each = ${total:.2f}")

big_number = 2345678.9
print(f"Population: {big_number:,.0f}")


# ------------------------------------------------------------
# Example 4: Percentages
# ------------------------------------------------------------
print("\n=== Example 4: Percentages ===")

correct = 17
questions = 20
print(f"Score: {correct}/{questions} = {correct / questions:.0%}")


# ------------------------------------------------------------
# Example 5: A neat table
# ------------------------------------------------------------
print("\n=== Example 5: A neat table ===")

results = [("Ava", 92.5), ("Benjamin", 78.25), ("Cara", 85)]
print(f"{'Name':<10}{'Score':>8}")
print("-" * 18)
for name, score in results:
    print(f"{name:<10}{score:>8.1f}")


# ------------------------------------------------------------
# Example 6: Padding numbers with zeros
# ------------------------------------------------------------
print("\n=== Example 6: Padding numbers with zeros ===")

for n in [1, 12, 123]:
    print(f"Ticket {n:04}")

hours, minutes = 9, 5
print(f"Time: {hours:02}:{minutes:02}")


# ------------------------------------------------------------
# Example 7: Debugging with =
# ------------------------------------------------------------
print("\n=== Example 7: Debugging with = ===")

x = 8
y = 3
print(f"{x=}, {y=}, {x // y=}")


# ------------------------------------------------------------
# Example 8: Using a different quote inside
# ------------------------------------------------------------
print("\n=== Example 8: Using a different quote inside ===")

pet = {"name": "Rex", "type": "dog"}
print(f"{pet['name']} is a {pet['type']}.")
