==========================
List Comprehensions
==========================

See docs at: https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
See ref video at: https://www.youtube.com/watch?v=3dt4OGnU5sM


| Anything that can be done with a for-loop can be done as a comprehension.

Syntax Summary
==============

.. code-block:: python

    new_list = [expression for item in iterable]
    new_list = [expression for item in iterable if condition]
    new_list = [value_if_true if test else value_if_false for item in iterable]
    new_list = [expression for item1 in iterable1 for item2 in iterable2]

.. list-table::
    :widths: 44 28 28
    :header-rows: 1

    *   - **Comprehension**
        - **Loop equivalent**
        - **Result**
    *   - ``[n for n in range(5)]``
        - ``lst.append(n)``
        - ``[0, 1, 2, 3, 4]``
    *   - ``[n * n for n in [1, 2, 3]]``
        - ``lst.append(n * n)``
        - ``[1, 4, 9]``
    *   - ``[w.upper() for w in ["hi", "yo"]]``
        - ``lst.append(w.upper())``
        - ``['HI', 'YO']``
    *   - ``[len(w) for w in ["cat", "emu"]]``
        - ``lst.append(len(w))``
        - ``[3, 3]``
    *   - ``[int(s) for s in ["4", "7"]]``
        - ``lst.append(int(s))``
        - ``[4, 7]``
    *   - ``[n for n in nums if n % 2 == 0]``
        - ``if`` inside the loop
        - only even numbers
    *   - ``[n for n in nums if n > 0 and n < 10]``
        - two tests
        - numbers from 1 to 9
    *   - ``["even" if n % 2 == 0 else "odd" for n in nums]``
        - ``if`` / ``else`` choosing the value
        - one word for **every** item
    *   - ``[(r, c) for r in "AB" for c in range(2)]``
        - nested loops
        - ``[('A', 0), ('A', 1), ('B', 0), ('B', 1)]``
    *   - ``[x for row in grid for x in row]``
        - nested loops
        - flattens a list of lists
    *   - ``[[0] * 3 for _ in range(2)]``
        - build each row
        - ``[[0, 0, 0], [0, 0, 0]]``

.. admonition:: Where does the if go?
    :class: tip

    - **Filter** (keep only some items): ``if`` goes at the **end**: ``[n for n in nums if n > 0]``
    - **Choose a value** for every item: ``if ... else`` goes at the **start**: ``["+" if n > 0 else "-" for n in nums]``
    - Read a comprehension as: "make **expression** for each **item** in **iterable** (if **condition**)".

----

List comprehension
=====================================

| List comprehensions provide a concise way to create lists. They are more readable than other approaches.
| They are used to make new lists where each element is the result of some operations applied to each member of another sequence or iterable.
| They can create a subsequence of those elements that satisfy a certain condition.

Syntax:

.. py:function:: new_list = [expression for item in iterable]

    :param expression: the item variable only (e.g. x) or any expression such as one that uses the item variable (e.g. x * x).
    :param item:  a variable.
    :param iterable: iterable objects like strings, lists, dictionaries, range function and others.

| A list comprehension consists of brackets containing an expression followed by a for clause.
| The result will be a new list created by evaluating the expression in the context of the for clause.


----

The first 2 examples illustrate simple list comprehensions without doing anything with the values.


List Example: list
-------------------------

| In the code below, a for-loop is used to get each value from an original list then append it to a new list, my_list.


.. code-block:: python

    nums = [1, 3, 6, 10, 15, 21, 28]

    # I want 'n' for each 'n' in nums
    my_list = []
    for n in nums:
        my_list.append(n)
    print(my_list)

| The printed list is: [1, 3, 6, 10, 15, 21, 28]
| The list comprehension, ``my_list_comprehension = [n for n in nums]``, does this in one line.

.. code-block:: python

    nums = [1, 3, 6, 10, 15, 21, 28]
    
    my_list_comprehension = [n for n in nums]
    print(my_list_comprehension)

| The diagram below has colouring to compare the use of for-loops with comprehensions.

.. image:: images/list_comprehension_colours1.png
    :scale: 60%

----

List Example: range
-------------------------   

| In the code below, a for-loop is used to get each value from the range function then append it to a new list, my_list.


.. code-block:: python

    # I want 'n' for each 'n' from 1 to 10
    my_list = []
    for n in range(1, 11):
        my_list.append(n)
    print(my_list)

| The printed list is: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
| The list comprehension, ``my_list_comprehension = [n for n in range(1, 11)]``, does this in one line.

.. code-block:: python

    my_list_comprehension = [n for n in range(1, 11)]
    print(my_list_comprehension)


----

List Example: n * n
-----------------------

| In the code below, a for-loop is used to get each value from an original list then append a calculated valu, n * n, to a new list, my_list.


.. code-block:: python

    nums = [1, 3, 6, 10, 15, 21, 28]

    # I want 'n*n' for each 'n' in nums
    my_list = []
    for n in nums:
        my_list.append(n * n)
    print(my_list)

| The printed list is: [1, 9, 36, 100, 225, 441, 784]
| The list comprehension, ``my_list_comprehension = [n * n for n in nums]``, does this in one line.

.. code-block:: python

    nums = [1, 3, 6, 10, 15, 21, 28]

    my_list_comprehension = [n * n for n in nums]
    print(my_list_comprehension)

| The diagram below has colouring to compare the use of for-loops with comprehensions.

.. image:: images/list_comprehension_colours2.png
    :scale: 60%

----

Practice Questions
--------------------

.. admonition:: Tasks

    1. Use a list comprehension to create a list of 2 * n for each n in [0, 1, 1, 2, 3, 5, 8].
    2. Use a list comprehension to create a list of 2 * n - 1  for each n in [2, 4, 6, 8, 10].
    3. Use a list comprehension to create a list of n ** 3  for each n in [1, 2, 3, 4].

----


List comprehension: conditions
=====================================

Syntax:

.. py:function:: new_list = [expression for item in iterable if condition == True]

    :param expression: the item variable only (e.g. x) or any expression such as one that uses the item variable (e.g. x*x, x.upper()).
    :param item:  variable.
    :param iterable: iterable objects like strings, lists, dictionaries, range function and others.
    :param condition: any condition.

| A list comprehension consists of brackets containing an expression followed by a for clause, then zero or more for or if clauses.
| The result will be a new list resulting from evaluating the expression in the context of the for and if clauses which follow it.
| e.g newlist = [2 * n for n in range(5) if n % 2 = 0]

----

List Example: Modulo
------------------------

| In the code below, a for-loop is used to get a list of event numbers from a list.
| The modulo, ``n % 2``, returns 0 for even numbers.


.. code-block:: python

    nums = [1, 3, 6, 10, 15, 21, 28]

    # I want n for each n in nums if n is even
    my_list = []
    for n in nums:
        if n % 2 == 0:
            my_list.append(n)
    print(my_list)

| The printed list is: [6, 10, 28]
| The list comprehension, ``my_list_comprehension = [n for n in nums if n % 2 == 0]``, does this in one line.

.. code-block:: python

    nums = [1, 3, 6, 10, 15, 21, 28]

    # I want n for each n in nums if n is even
    my_list_comprehension = [n for n in nums if n % 2 == 0]
    print(my_list_comprehension)

| The diagram below has colouring to compare the use of for-loops with comprehensions.

.. image:: images/list_comprehension_colours_conditional.png
    :scale: 60%

----

Practice Questions
--------------------

.. admonition:: Tasks

    1. Use a list comprehension to create a list of even n for each n in [1, 2, 3, 5, 8].
    2. Use a list comprehension to create a list of odd n for each n in [1, 2, 3, 5, 8].

----


List comprehension: nested
=====================================

Syntax:

.. py:function:: new_list = [expression for item1 in iterable1 for item2 in iterable2]

    :param expression: an expression using item1 and item2.
    :param item2:  variable for iterable1.
    :param iterable1: iterable objects like strings, lists, dictionaries, range function and others.
    :param item2:  variable for iterable2.
    :param iterable2: a second iterable objects like strings, lists, dictionaries, range function and others.


List Example: grid coordinates
-----------------------------------

| In the code below, a nested for-loop is used to get a list of grid coordinates.
| Each grid coordinate is a tuple. e.g. ('A', 1)

.. image:: images/grid.png
    :scale: 60%


| The output will be: [('A', 1), ('A', 2), ('A', 3), ('A', 4), ('B', 1), ('B', 2), ('B', 3), ('B', 4), ('C', 1), ('C', 2), ('C', 3), ('C', 4), ('D', 1), ('D', 2), ('D', 3), ('D', 4)]

.. code-block:: python

    # I want a (letter, num) pair for each letter in 'ABCD' and each number in '1234'
    my_list = []
    for letter in "ABCD":
        for num in range(1, 5):
            my_list.append((letter, num))
    print(my_list)

| The list comprehension does the nested for-loop in one line.

.. code-block:: python

    my_list_comprehension = [(letter, num) for letter in "ABCD" for num in range(1, 5)]
    print(my_list_comprehension)

| The diagram has colouring to compare the use of for-loops with comprehensions.

.. image:: images/list_comprehension_colours_nested.png
    :scale: 60%

----

Practice Questions
--------------------

.. admonition:: Tasks

    1. Starting with two lists, ['A', 'B'], ['X', 'Y'], use a list comprehension to create the list: [('A', 'X'), ('A', 'Y'), ('B', 'X'), ('B', 'Y')].
    2. Starting with two lists, ['A', 'B'], ['X', 'Y'], use a list comprehension to create the list: ['AvX', 'AvY', 'BvX', 'BvY'].

----

Summary Examples
--------------------

.. code-block:: python
    
    my_list_comprehension = [n for n in nums]
    my_list_comprehension = [n for n in range(1, 11)]
    my_list_comprehension = [n * n for n in nums]
    my_list_comprehension = [n for n in nums if n % 2 == 0]
    my_list_comprehension = [(letter, num) for letter in "ABCD" for num in range(1, 5)]

----

Set Comprehension on a List
primes = [2, 2, 2, 3, 3, 5, 5, 5, 7, 11, 11, 13, 13, 13, 13]
primes_squared = {p*p for p in primes}
print(primes_squared)

More Complex Expressions: quadratic transformation
Any expression is allowed. More complex expressions can be put in parentheses.
Here, quadratic equation:
2x^2 + 5x + 10

transformed = {(2*x*x + 5*x + 10) for x in primes}
print(transformed)

----

Making a 2D array from a list
------------------------------

| A list will be split up into a lists of lists, simulating a 2D array.
| In the code below, a list is organised into a 2d array with x elements in each row.
| [1, 3, 5, 7, 9, 11] will become [[1, 3, 5], [7, 9, 11]].
| The first loop, ``for i in range(0, len(nums), x)``, becomes ``for i in range(0, 6, 3)`` which has i values of 0 and 3.
| The second loop, ``for j in range(i, i+x)``, becomes ``for j in range(0, 3)`` when i is 0, and ``for j in range(3,6)`` when i is 3

.. code-block:: python

    nums = [1, 3, 5, 7, 9, 11]
    x = 3

    list_2d = []
    for i in range(0, len(nums), x):
        rowlist = []
        for j in range(i, i+x):
            rowlist.append(nums[j])
        list_2d.append(rowlist)
    print(list_2d)
    # [[1, 3, 5], [7, 9, 11]]

| The code below achieves the same result in a list comprehension.

.. code-block:: python

    nums = [1, 3, 5, 7, 9, 11]
    x = 3
    list_2d = [nums[i:i+x] for i in range(0, len(nums), x)]
    print(list_2d)
    # [[1, 3, 5], [7, 9, 11]]

----

More Worked Examples
====================

| Download all the worked examples on this page as one file: :download:`list_comprehensions_examples.py <files/list_comprehensions_examples.py>`

Example 1: Converting text to numbers
-------------------------------------

.. code-block:: python

    typed = "12 7 30 5"
    numbers = [int(t) for t in typed.split()]
    print(numbers)
    print("Total:", sum(numbers))

**Output:**

.. code-block:: text

    [12, 7, 30, 5]
    Total: 54


Example 2: Changing strings
---------------------------

.. code-block:: python

    names = ["  ava ", "BEN", "cara  "]
    clean = [n.strip().capitalize() for n in names]
    print(clean)

    initials = [n[0] for n in clean]
    print(initials)

**Output:**

.. code-block:: text

    ['Ava', 'Ben', 'Cara']
    ['A', 'B', 'C']


Example 3: Filtering with a condition
-------------------------------------

.. code-block:: python

    marks = [45, 82, 67, 39, 90, 58]
    passed = [m for m in marks if m >= 50]
    high = [m for m in marks if m >= 80]
    print(passed)
    print(high)
    print(f"{len(passed)} of {len(marks)} passed")

**Output:**

.. code-block:: text

    [82, 67, 90, 58]
    [82, 90]
    4 of 6 passed


Example 4: if-else to choose each value
---------------------------------------

.. code-block:: python

    marks = [45, 82, 67, 39]
    results = ["Pass" if m >= 50 else "Fail" for m in marks]
    print(results)

    temps = [12, 25, 31, 18]
    labels = ["hot" if t >= 30 else "warm" if t >= 20 else "cool" for t in temps]
    print(labels)

**Output:**

.. code-block:: text

    ['Fail', 'Pass', 'Pass', 'Fail']
    ['cool', 'warm', 'hot', 'cool']


Example 5: Words with a letter
------------------------------

.. code-block:: python

    animals = ["koala", "emu", "wombat", "kangaroo", "echidna"]
    with_k = [a for a in animals if "k" in a]
    long_names = [a.upper() for a in animals if len(a) > 5]
    print(with_k)
    print(long_names)

**Output:**

.. code-block:: text

    ['koala', 'kangaroo']
    ['WOMBAT', 'KANGAROO', 'ECHIDNA']


Example 6: Flattening a list of lists
-------------------------------------

.. code-block:: python

    groups = [["Ava", "Ben"], ["Cara"], ["Dev", "Eli", "Fay"]]
    everyone = [name for group in groups for name in group]
    print(everyone)

**Output:**

.. code-block:: text

    ['Ava', 'Ben', 'Cara', 'Dev', 'Eli', 'Fay']


Example 7: Making a times table grid
------------------------------------

.. code-block:: python

    table = [[row * col for col in range(1, 5)] for row in range(1, 5)]
    for row in table:
        print(row)

**Output:**

.. code-block:: text

    [1, 2, 3, 4]
    [2, 4, 6, 8]
    [3, 6, 9, 12]
    [4, 8, 12, 16]


Example 8: Loop and comprehension side by side
----------------------------------------------

.. code-block:: python

    words = ["sun", "moon", "star", "sky"]

    lengths_loop = []
    for w in words:
        if w.startswith("s"):
            lengths_loop.append(len(w))

    lengths_comp = [len(w) for w in words if w.startswith("s")]

    print(lengths_loop)
    print(lengths_comp)

**Output:**

.. code-block:: text

    [3, 4, 3]
    [3, 4, 3]


Example 9: Using enumerate and zip
----------------------------------

.. code-block:: python

    names = ["Ava", "Ben", "Cara"]
    scores = [88, 72, 95]

    report = [f"{n}: {s}" for n, s in zip(names, scores)]
    numbered = [f"{i}. {n}" for i, n in enumerate(names, 1)]
    print(report)
    print(numbered)

**Output:**

.. code-block:: text

    ['Ava: 88', 'Ben: 72', 'Cara: 95']
    ['1. Ava', '2. Ben', '3. Cara']


.. admonition:: Common mistakes
    :class: warning

    - Putting a filter ``if`` at the front without ``else``: ``[n if n > 0 for n in nums]`` is a ``SyntaxError``.
    - Writing the loops in the wrong order when nesting. Use the same order as the for-loops would be written.
    - Making a comprehension so long it is hard to read. A normal loop is fine when the logic is complicated.
    - ``[[0] * 3] * 2`` makes two rows that are the **same** list. Use ``[[0] * 3 for _ in range(2)]``.

----

Extra Practice
==============

Fill in the code
----------------

.. fillin::

    nums = [3, 8, 12, 5, 6]

    # Double every number
    doubled = [n @@*@@ 2 for n in nums]

    # Keep only numbers over 5
    big = [n @@for@@ n in nums @@if@@ n > 5]

    # "even" or "odd" for each number
    kinds = ["even" if n % 2 == 0 @@else@@ "odd" for n in nums]

    # Length of each word
    lengths = [@@len@@(w) for w in words]

.. fillin::

    print([n for n in range(4)][-1])            # @@3@@
    print(len([n for n in range(10) if n > 6])) # @@3@@
    print(sum([n * n for n in [1, 2, 3]]))      # @@14@@
    print([w[0] for w in ["cat", "dog"]][1])    # @@d@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the items into the gaps to complete the comprehensions.
    :show-code:

    temps = [14, 22, 31, 9, 27]
    warm = [t @@for@@ t in temps @@if@@ t >= 20]
    labels = ["hot" if t > 25 @@else@@ "ok" for t in temps]
    as_text = [@@str@@(t) + "C" for t in temps]
    grid = [[0] * 3 for _ in @@range@@(2)]
    print(warm, labels, as_text, grid)

Code ordering
-------------

**Example 1:** Use a loop to build a list of squares of even numbers.

.. ordering::

    squares = []
    for n in range(1, 11):
        if n % 2 == 0:
            squares.append(n * n)
    print(squares)

----

**Example 2:** Clean a list of names and keep only the long ones.

.. ordering::

    names = [" ava ", "benjamin", " CHARLOTTE"]
    clean = [n.strip().title() for n in names]
    long_names = [n for n in clean if len(n) > 5]
    print(long_names)

Extra multiple choice questions
-------------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``[n * 10 for n in range(3)]`` give?

        [x] [0, 10, 20] | Correct!
        [ ] [10, 20, 30] | Incorrect. range(3) starts at 0.
        [ ] [0, 1, 2] | Incorrect. Each n is multiplied by 10.
        [ ] 30 | Incorrect.


    .. multichoice::

        What does ``[w for w in ["a", "bb", "ccc"] if len(w) > 1]`` give?

        [x] ["bb", "ccc"] | Correct!
        [ ] ["a"] | Incorrect.
        [ ] [2, 3] | Incorrect. The expression is w, not len(w).
        [ ] ["a", "bb", "ccc"] | Incorrect.


    .. multichoice::

        Which comprehension is written correctly?

        [x] ``["big" if n > 5 else "small" for n in nums]`` | Correct!
        [ ] ``["big" if n > 5 for n in nums]`` | Incorrect. A front if needs an else.
        [ ] ``[for n in nums if n > 5]`` | Incorrect. The expression is missing.
        [ ] ``[n for nums in n]`` | Incorrect. The names are the wrong way round.


    .. multichoice::

        What does ``[x for row in [[1, 2], [3]] for x in row]`` give?

        [x] [1, 2, 3] | Correct! It flattens the nested list.
        [ ] [[1, 2], [3]] | Incorrect.
        [ ] [1, 3] | Incorrect.
        [ ] Error | Incorrect.


    .. multichoice::

        What does ``[(a, b) for a in "xy" for b in "12"]`` give first?

        [x] ("x", "1") | Correct! The outer loop is a, the inner loop is b.
        [ ] ("1", "x") | Incorrect.
        [ ] ("x", "y") | Incorrect.
        [ ] ("y", "2") | Incorrect. That is the last pair.


    .. multichoice::

        What does ``len([n for n in range(1, 21) if n % 5 == 0])`` give?

        [x] 4 | Correct! 5, 10, 15 and 20.
        [ ] 5 | Incorrect. range(1, 21) does not include 25.
        [ ] 20 | Incorrect.
        [ ] 3 | Incorrect.


    .. multichoice::

        Which comprehension turns ``["3", "8"]`` into ``[3, 8]``?

        [x] ``[int(s) for s in ["3", "8"]]`` | Correct!
        [ ] ``[s for int in ["3", "8"]]`` | Incorrect.
        [ ] ``int([s for s in ["3", "8"]])`` | Incorrect. int() cannot convert a list.
        [ ] ``[str(s) for s in ["3", "8"]]`` | Incorrect. These are already strings.


    .. multichoice::

        Why is ``[[0] * 3 for _ in range(2)]`` better than ``[[0] * 3] * 2`` for a grid?

        [x] It makes two separate rows; the second way makes two names for one row | Correct!
        [ ] It is shorter | Incorrect.
        [ ] The second way is a SyntaxError | Incorrect.
        [ ] It makes three rows | Incorrect.
