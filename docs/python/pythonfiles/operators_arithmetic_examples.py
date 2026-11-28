"""Operators Arithmetic: worked examples from the operators_arithmetic page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Basic arithmetic
# ------------------------------------------------------------
print("\n=== Basic arithmetic ===")

a = 9
b = 2

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)


# ------------------------------------------------------------
# Example: Celsius to Fahrenheit
# ------------------------------------------------------------
print("\n=== Example: Celsius to Fahrenheit ===")

celsius_temp = 30
fahrenheit_temp = celsius_temp * 9 / 5 + 32
print(fahrenheit_temp)


# ------------------------------------------------------------
# Example: Area and perimeter of a rectangle
# ------------------------------------------------------------
print("\n=== Example: Area and perimeter of a rectangle ===")

length = 12
width = 5

area = length * width
perimeter = 2 * (length + width)

print("Area:", area)
print("Perimeter:", perimeter)


# ------------------------------------------------------------
# Example: Average of three test scores
# ------------------------------------------------------------
print("\n=== Example: Average of three test scores ===")

score1 = 72
score2 = 85
score3 = 90

average = (score1 + score2 + score3) / 3
print("Average:", average)

# Without brackets, only score3 is divided by 3
wrong = score1 + score2 + score3 / 3
print("Wrong answer:", wrong)


# ------------------------------------------------------------
# Division: / vs // vs %
# ------------------------------------------------------------
print("\n=== Division: / vs // vs % ===")

lollies = 17
friends = 5

print("Exact share:", lollies / friends)
print("Each friend gets:", lollies // friends)
print("Lollies left over:", lollies % friends)


# ------------------------------------------------------------
# Example: Odd or even
# ------------------------------------------------------------
print("\n=== Example: Odd or even ===")

for number in [3, 8, 15, 22]:
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")


# ------------------------------------------------------------
# Example: Minutes to hours and minutes
# ------------------------------------------------------------
print("\n=== Example: Minutes to hours and minutes ===")

total_minutes = 135

hours = total_minutes // 60
minutes = total_minutes % 60

print(f"{total_minutes} minutes is {hours} hours and {minutes} minutes")


# ------------------------------------------------------------
# Example: Getting the last digit of a number
# ------------------------------------------------------------
print("\n=== Example: Getting the last digit of a number ===")

number = 4728
last_digit = number % 10
without_last = number // 10
print(last_digit)
print(without_last)


# ------------------------------------------------------------
# Powers with **
# ------------------------------------------------------------
print("\n=== Powers with ** ===")

print(2 ** 3)      # 2 x 2 x 2
print(5 ** 2)      # 5 squared
print(10 ** 6)     # one million
print(9 ** 0.5)    # square root of 9

side = 4
print("Area of square:", side ** 2)
print("Volume of cube:", side ** 3)


# ------------------------------------------------------------
# Order of operations
# ------------------------------------------------------------
print("\n=== Order of operations ===")

print(2 + 3 * 4)
print((2 + 3) * 4)
print(10 - 4 - 3)
print(2 * 3 ** 2)
print((2 * 3) ** 2)
print(20 / 4 * 2)
