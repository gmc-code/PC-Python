"""Lists: worked examples from the lists page.

Run this file and compare the output with the page.
"""

# ------------------------------------------------------------
# Example 1: Building a list
# ------------------------------------------------------------
print("\n=== Example 1: Building a list ===")

shopping = []
shopping.append("milk")
shopping.append("bread")
shopping.insert(0, "eggs")
shopping.extend(["apples", "cheese"])
print(shopping)
print("Items:", len(shopping))


# ------------------------------------------------------------
# Example 2: Removing items
# ------------------------------------------------------------
print("\n=== Example 2: Removing items ===")

queue = ["Ava", "Ben", "Cara", "Dev", "Eli"]

queue.remove("Cara")      # remove by value
first = queue.pop(0)      # remove by position and keep it
last = queue.pop()        # remove the last item
print("Served:", first, "and", last)
print("Still waiting:", queue)


# ------------------------------------------------------------
# Example 3: Indexing and slicing
# ------------------------------------------------------------
print("\n=== Example 3: Indexing and slicing ===")

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
print(months[0])
print(months[-1])
print(months[1:4])
print(months[:3])
print(months[3:])
print(months[::2])


# ------------------------------------------------------------
# Example 4: Changing items
# ------------------------------------------------------------
print("\n=== Example 4: Changing items ===")

scores = [70, 55, 90]
scores[1] = 60            # fix a marking mistake
scores[-1] += 5           # bonus for the last student
print(scores)


# ------------------------------------------------------------
# Example 5: sort() vs sorted()
# ------------------------------------------------------------
print("\n=== Example 5: sort() vs sorted() ===")

marks = [67, 92, 45, 81]

top = sorted(marks, reverse=True)
print("Sorted copy:", top)
print("Original:", marks)

marks.sort()
print("After sort():", marks)

names = ["cara", "Ava", "ben"]
names.sort()
print(names)              # capitals come first


# ------------------------------------------------------------
# Example 6: Statistics
# ------------------------------------------------------------
print("\n=== Example 6: Statistics ===")

rainfall = [12, 0, 5, 22, 3, 0, 8]
print("Total:", sum(rainfall))
print("Wettest day:", max(rainfall))
print("Dry days:", rainfall.count(0))
print("Average:", round(sum(rainfall) / len(rainfall), 1))
print("Wettest day number:", rainfall.index(max(rainfall)) + 1)


# ------------------------------------------------------------
# Example 7: Filtering into a new list
# ------------------------------------------------------------
print("\n=== Example 7: Filtering into a new list ===")

numbers = [4, 11, 7, 20, 15, 2]
big = []
for n in numbers:
    if n > 10:
        big.append(n)
print(big)


# ------------------------------------------------------------
# Example 8: Lists that share and lists that copy
# ------------------------------------------------------------
print("\n=== Example 8: Lists that share and lists that copy ===")

original = [1, 2, 3]
same = original           # another name for the same list
copy = original.copy()    # a separate list

original.append(4)
print(same)
print(copy)


# ------------------------------------------------------------
# Example 9: A list of lists
# ------------------------------------------------------------
print("\n=== Example 9: A list of lists ===")

seats = [["Ava", "Ben"], ["Cara", "Dev"], ["Eli", "Fay"]]
print(seats[1])
print(seats[1][0])
for row in seats:
    print(" | ".join(row))
