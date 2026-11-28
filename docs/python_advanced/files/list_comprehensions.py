"""List comprehension examples, each shown next to the for-loop that does the same job.

Pattern:  [expression for item in iterable if condition]
"""

# ---------------------------------------------------------------
# 1. Copy and transform
# ---------------------------------------------------------------
nums = [1, 3, 6, 10, 15]

squares_loop = []
for n in nums:
    squares_loop.append(n * n)

squares = [n * n for n in nums]
print(squares_loop)              # [1, 9, 36, 100, 225]
print(squares)                   # [1, 9, 36, 100, 225]

# ---------------------------------------------------------------
# 2. Filter with a condition (if at the end)
# ---------------------------------------------------------------
evens = [n for n in nums if n % 2 == 0]
print(evens)                     # [6, 10]

# ---------------------------------------------------------------
# 3. Choose a value with if-else (if-else at the front)
# ---------------------------------------------------------------
labels = ["even" if n % 2 == 0 else "odd" for n in nums]
print(labels)                    # ['odd', 'odd', 'even', 'even', 'odd']

# ---------------------------------------------------------------
# 4. Strings
# ---------------------------------------------------------------
names = ["  ava ", "BEN", "cara"]
clean = [name.strip().title() for name in names]
print(clean)                     # ['Ava', 'Ben', 'Cara']
print([len(name) for name in clean])   # [3, 3, 4]

# ---------------------------------------------------------------
# 5. Nested loops: grid coordinates
# ---------------------------------------------------------------
coords = [(letter, num) for letter in "AB" for num in range(1, 4)]
print(coords)    # [('A', 1), ('A', 2), ('A', 3), ('B', 1), ('B', 2), ('B', 3)]

# ---------------------------------------------------------------
# 6. Flatten a list of lists
# ---------------------------------------------------------------
groups = [[1, 2], [3], [4, 5, 6]]
flat = [x for group in groups for x in group]
print(flat)                      # [1, 2, 3, 4, 5, 6]

# ---------------------------------------------------------------
# 7. Make a 2D list (rows of x items) from a 1D list
# ---------------------------------------------------------------
nums = [1, 3, 5, 7, 9, 11]
x = 3

# Comprehension: take slices nums[0:3], nums[3:6], ...
list_2d = [nums[i:i + x] for i in range(0, len(nums), x)]
print(list_2d)                   # [[1, 3, 5], [7, 9, 11]]

# The same with nested for-loops
list_2d = []
for i in range(0, len(nums), x):
    rowlist = []
    for j in range(i, i + x):
        rowlist.append(nums[j])
    list_2d.append(rowlist)
print(list_2d)                   # [[1, 3, 5], [7, 9, 11]]

# ---------------------------------------------------------------
# 8. A times table grid
# ---------------------------------------------------------------
table = [[row * col for col in range(1, 4)] for row in range(1, 4)]
for row in table:
    print(row)
# [1, 2, 3]
# [2, 4, 6]
# [3, 6, 9]
