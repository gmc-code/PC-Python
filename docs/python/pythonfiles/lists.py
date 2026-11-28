"""Lists: examples of the most useful list operations.

Run this file and compare each printed line with the comment above it.
"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# ---------------------------------------------------------------
# Indexing and slicing
# ---------------------------------------------------------------
print("--- Indexing and slicing ---")
print(numbers[0])       # 1   first item
print(numbers[1])       # 2   second item
print(numbers[-1])      # 9   last item
print(numbers[-2])      # 8   second last item
print(numbers[:2])      # [1, 2]         first two items
print(numbers[2:])      # [3, 4, ... 9]  from index 2 to the end
print(numbers[1:3])     # [2, 3]         index 1 up to (not including) 3
print(numbers[::2])     # [1, 3, 5, 7, 9] every second item

# ---------------------------------------------------------------
# Length and membership
# ---------------------------------------------------------------
print("--- Length and membership ---")
print(len(numbers))     # 9
print(1 in numbers)     # True
print(0 in numbers)     # False

# ---------------------------------------------------------------
# Changing and adding items
# ---------------------------------------------------------------
print("--- Changing and adding ---")
numbers[0] = 99                 # change the first item
print(numbers)
numbers.insert(0, 55)           # add 55 at the start
print(numbers)
numbers.append(33)              # add 33 at the end
print(numbers)
numbers.extend([12, 13, 14])    # add several items at the end
print(numbers)

# ---------------------------------------------------------------
# Removing items
# ---------------------------------------------------------------
print("--- Removing ---")
numbers.remove(33)              # remove by value
print(numbers)

digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
popped = digits.pop(1)          # remove by position and keep the value
print(popped)                   # 1
print(digits)
last = digits.pop()             # no position: removes the last item
print(last)                     # 9
del digits[0]                   # delete by position
print(digits)

# ---------------------------------------------------------------
# Sorting and reversing
# ---------------------------------------------------------------
print("--- Sorting and reversing ---")
marks = [67, 92, 45, 81]
print(sorted(marks))                # new sorted list: [45, 67, 81, 92]
print(marks)                        # original unchanged
marks.sort()                        # sorts the list itself
print(marks)
marks.sort(reverse=True)            # largest first
print(marks)
marks.reverse()                     # flip the current order
print(marks)

# ---------------------------------------------------------------
# Copying and clearing
# ---------------------------------------------------------------
print("--- Copying and clearing ---")
original = [1, 2, 3]
same = original                     # another name for the SAME list
copy = original.copy()              # a separate list
original.append(4)
print(same)                         # [1, 2, 3, 4]
print(copy)                         # [1, 2, 3]
original.clear()
print(original)                     # []

# ---------------------------------------------------------------
# Joining and repeating
# ---------------------------------------------------------------
print("--- Joining and repeating ---")
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(list1 + list2)                # [1, 2, 3, 4, 5, 6]
print(list1 * 3)                    # [1, 2, 3, 1, 2, 3, 1, 2, 3]
print(list(range(1, 10)))           # [1, 2, ... 9]

# ---------------------------------------------------------------
# Useful built-in functions
# ---------------------------------------------------------------
print("--- sum, min, max, count, index ---")
rainfall = [12, 0, 5, 22, 3, 0, 8]
print(sum(rainfall))                # 50
print(min(rainfall))                # 0
print(max(rainfall))                # 22
print(rainfall.count(0))            # 2
print(rainfall.index(22))           # 3

# ---------------------------------------------------------------
# Building a new list with a loop (filtering)
# ---------------------------------------------------------------
print("--- Building lists with loops ---")
evens = []
odds = []
for num in range(1, 10):
    if num % 2 == 0:
        evens.append(num)
    else:
        odds.append(num)
print(evens)                        # [2, 4, 6, 8]
print(odds)                         # [1, 3, 5, 7, 9]

# The same thing with list comprehensions (a shorter way, Year 9+)
evens = [num for num in range(1, 10) if num % 2 == 0]
odds = [num for num in range(1, 10) if num % 2 != 0]
squares = [num ** 2 for num in range(1, 6)]
print(evens)
print(odds)
print(squares)                      # [1, 4, 9, 16, 25]

# ---------------------------------------------------------------
# A list of lists
# ---------------------------------------------------------------
print("--- List of lists ---")
seats = [["Ava", "Ben"], ["Cara", "Dev"]]
print(seats[1])                     # ['Cara', 'Dev']
print(seats[1][0])                  # Cara
for row in seats:
    print(" | ".join(row))
