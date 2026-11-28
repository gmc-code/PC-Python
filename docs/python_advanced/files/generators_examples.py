"""Generators: worked examples from the generators page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Generator via a for-loop
# ------------------------------------------------------------
print("\n=== Generator via a for-loop ===")

# I want to yield 'n * n' for each 'n' in nums
nums = [1, 2, 3, 4, 5]


def gen_squares(nums):
    for n in nums:
        yield n * n


my_gen_squares = gen_squares(nums)

for num in my_gen_squares:
    print(num, end=" ")


# ------------------------------------------------------------
# Seeing how yield pauses
# ------------------------------------------------------------
print("\n=== Seeing how yield pauses ===")

def three_steps():
    print("  starting")
    yield 1
    print("  carrying on")
    yield 2
    print("  nearly done")
    yield 3

gen = three_steps()
print(next(gen))
print(next(gen))
print(next(gen))
try:
    next(gen)
except StopIteration:
    print("No more values")


# ------------------------------------------------------------
# Generator comprehension
# ------------------------------------------------------------
print("\n=== Generator comprehension ===")

# I want to yield 'n * n' for each 'n' in nums
nums = [1, 2, 3, 4, 5]

my_gen_squares = (x * x for x in nums)

for num in my_gen_squares:
    print(num, end=" ")


# ------------------------------------------------------------
# A generator is used up after one loop
# ------------------------------------------------------------
print("\n=== A generator is used up after one loop ===")

evens = (n for n in range(10) if n % 2 == 0)
print(list(evens))
print(list(evens))       # already used up


# ------------------------------------------------------------
# Example: Countdown generator
# ------------------------------------------------------------
print("\n=== Example: Countdown generator ===")

def countdown(start):
    while start > 0:
        yield start
        start -= 1

for n in countdown(5):
    print(n, end=" ")
print("Lift off!")


# ------------------------------------------------------------
# Example: Endless generator with a stop
# ------------------------------------------------------------
print("\n=== Example: Endless generator with a stop ===")

def multiples_of(n):
    value = n
    while True:
        yield value
        value += n

for m in multiples_of(7):
    if m > 50:
        break
    print(m, end=" ")
print()


# ------------------------------------------------------------
# Example: Fibonacci numbers
# ------------------------------------------------------------
print("\n=== Example: Fibonacci numbers ===")

def fibonacci(count):
    a, b = 0, 1
    for _ in range(count):
        yield a
        a, b = b, a + b

print(list(fibonacci(10)))


# ------------------------------------------------------------
# Example: Totals without building a list
# ------------------------------------------------------------
print("\n=== Example: Totals without building a list ===")

print(sum(n * n for n in range(1, 101)))
print(max(len(w) for w in ["cat", "giraffe", "emu"]))
print(any(t > 35 for t in [28, 31, 37, 30]))


# ------------------------------------------------------------
# Example: Memory used by a list and a generator
# ------------------------------------------------------------
print("\n=== Example: Memory used by a list and a generator ===")

import sys

big_list = [n for n in range(100000)]
big_gen = (n for n in range(100000))

print("List bytes:", sys.getsizeof(big_list) > 100000)
print("Generator bytes:", sys.getsizeof(big_gen) < 500)
