==========================
Enumerate
==========================

| See: Python enumerate: https://www.w3schools.com/python/ref_func_enumerate.asp
| The ``enumerate()`` function takes a collection (e.g. a list) and gives back each item **together with a counter**.
| It saves you from keeping your own counter variable or using ``range(len(...))``.

----

Syntax Summary
==============

.. py:function:: enumerate(iterable, start=0)

    :param iterable: An iterable object, such as a list, tuple, string or dictionary.
    :param start: The number to start counting from. Default 0.

.. list-table::
    :widths: 40 30 30
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **Gives**
    *   - ``for i, item in enumerate(seq):``
        - ``enumerate(["a", "b"])``
        - ``(0, 'a')``, ``(1, 'b')``
    *   - ``for i, item in enumerate(seq, start=1):``
        - ``enumerate(["a", "b"], 1)``
        - ``(1, 'a')``, ``(2, 'b')``
    *   - ``list(enumerate(seq))``
        - ``list(enumerate("hi"))``
        - ``[(0, 'h'), (1, 'i')]``
    *   - ``dict(enumerate(seq))``
        - ``dict(enumerate(["x", "y"]))``
        - ``{0: 'x', 1: 'y'}``
    *   - ``enumerate(d)``
        - ``enumerate({"a": 1})``
        - counts the **keys**
    *   - ``enumerate(d.items())``
        - ``for i, (k, v) in enumerate(d.items()):``
        - counter plus each (key, value) pair
    *   - In a comprehension
        - ``[f"{i}. {x}" for i, x in enumerate(seq, 1)]``
        - a numbered list of strings

.. admonition:: Why use enumerate?
    :class: tip

    These two loops do the same thing. The ``enumerate`` version is shorter and harder to get wrong.

    .. code-block:: python

        for i in range(len(names)):
            print(i, names[i])

        for i, name in enumerate(names):
            print(i, name)

----

Enumerate basics
================

| The enumerate object can be converted to a list of tuples or a dictionary.

.. code-block:: python

    fruit = ['apple', 'banana', 'cherry']

    print(list(enumerate(fruit)))
    print(dict(enumerate(fruit)))

**Output:**

.. code-block:: text

    [(0, 'apple'), (1, 'banana'), (2, 'cherry')]
    {0: 'apple', 1: 'banana', 2: 'cherry'}


| The enumerate object can be looped through using a for-loop.

.. code-block:: python

    fruit = ['apple', 'banana', 'cherry']

    for num, element in enumerate(fruit):
        print(num, element, end="; ")

**Output:**

.. code-block:: text

    0 apple; 1 banana; 2 cherry; 


Starting from 1
---------------

| People usually count from 1, so use ``start=1`` when printing for users.

.. code-block:: python

    podium = ["Ava", "Ben", "Cara"]
    for place, name in enumerate(podium, start=1):
        print(f"{place}. {name}")

**Output:**

.. code-block:: text

    1. Ava
    2. Ben
    3. Cara


Enumerating a string
--------------------

.. code-block:: python

    word = "python"
    for position, letter in enumerate(word):
        if letter in "aeiou":
            print("Vowel", letter, "at index", position)

**Output:**

.. code-block:: text

    Vowel o at index 4


----

Enumerating dictionaries
========================

| The keys of a dictionary can be enumerated.

.. code-block:: python

    shapes = {'a': 'triangle', 'b': 'square', 'c': 'pentagon'}

    for num, key in enumerate(shapes):
        print(num, key, end="; ")

**Output:**

.. code-block:: text

    0 a; 1 b; 2 c; 


| The values of a dictionary can be enumerated.

.. code-block:: python

    shapes = {'a': 'triangle', 'b': 'square', 'c': 'pentagon'}

    for num, value in enumerate(shapes.values()):
        print(num, value, end="; ")

**Output:**

.. code-block:: text

    0 triangle; 1 square; 2 pentagon; 


| The items of a dictionary can be enumerated.
| Each item is a tuple of (key, value) from the shapes dictionary, so it is unpacked with brackets: ``(key, value)``.

.. code-block:: python

    shapes = {'a': 'triangle', 'b': 'square', 'c': 'pentagon'}

    for num, (key, value) in enumerate(shapes.items()):
        print(num, key, value, end="; ")

**Output:**

.. code-block:: text

    0 a triangle; 1 b square; 2 c pentagon; 


----

Worked examples
===============

Example: Finding positions of a value
-------------------------------------

.. code-block:: python

    rolls = [3, 6, 2, 6, 1, 6]
    sixes = [i for i, roll in enumerate(rolls) if roll == 6]
    print("Sixes rolled on throws:", sixes)

**Output:**

.. code-block:: text

    Sixes rolled on throws: [1, 3, 5]


Example: A numbered menu
------------------------

.. code-block:: python

    menu = ["Start game", "Load game", "Settings", "Quit"]
    for number, option in enumerate(menu, start=1):
        print(f"[{number}] {option}")

    choice = 3                      # pretend the user typed 3
    print("You chose:", menu[choice - 1])

**Output:**

.. code-block:: text

    [1] Start game
    [2] Load game
    [3] Settings
    [4] Quit
    You chose: Settings


Example: Changing items in place
--------------------------------

| ``enumerate`` gives the index, so you can change the list while looping.

.. code-block:: python

    prices = [10, 25, 8, 40]
    for i, price in enumerate(prices):
        if price > 20:
            prices[i] = price * 0.9       # 10% off expensive items
    print(prices)

**Output:**

.. code-block:: text

    [10, 22.5, 8, 36.0]


Example: Line numbers for text
------------------------------

.. code-block:: python

    poem_lines = ["Roses are red", "Violets are blue", "Python is fun"]
    for line_no, line in enumerate(poem_lines, 1):
        print(f"{line_no:>3}: {line}")

**Output:**

.. code-block:: text

      1: Roses are red
      2: Violets are blue
      3: Python is fun


Example: Comparing with the item before
---------------------------------------

.. code-block:: python

    temps = [18, 21, 19, 24, 26]
    for i, t in enumerate(temps):
        if i > 0 and t > temps[i - 1]:
            print(f"Day {i + 1} was warmer than day {i}")

**Output:**

.. code-block:: text

    Day 2 was warmer than day 1
    Day 4 was warmer than day 3
    Day 5 was warmer than day 4


.. admonition:: Common mistakes
    :class: warning

    - The counter comes **first**: ``for i, x in enumerate(...)``, not ``for x, i in ...``.
    - Forgetting brackets when unpacking items: ``for i, (k, v) in enumerate(d.items()):``.
    - Expecting it to start at 1. It starts at 0 unless you give ``start=1``.

| Download all the worked examples on this page as one file: :download:`enumerate_examples.py <files/enumerate_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    names = ["Mia", "Leo", "Zoe"]

    # Loop with the position and the name
    for i, name in @@enumerate@@(names):
        print(i, name)

    # Start counting at 1
    for i, name in enumerate(names, start=@@1@@):
        print(i, name)

    # Counter, then key and value
    for i, (@@key@@, value) in enumerate(scores.items()):
        print(i, key, value)

.. fillin::

    letters = ["a", "b", "c"]
    print(list(enumerate(letters))[1][1])    # @@b@@
    print(dict(enumerate(letters))[2])       # @@c@@
    print(list(enumerate(letters, 5))[0][0]) # @@5@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the items into the gaps to print a numbered shopping list.
    :show-code:

    shopping = ["milk", "eggs", "bread"]
    for number, item in @@enumerate@@(shopping, @@start@@=1):
        print(@@number@@, item)
    positions = [i for i, item in enumerate(shopping) if item @@==@@ "eggs"]
    print(positions)

Code ordering
-------------

**Example 1:** Print a numbered list of planets starting at 1.

.. ordering::

    planets = ["Mercury", "Venus", "Earth"]
    for number, planet in enumerate(planets, start=1):
        print(number, planet)

----

**Example 2:** Double every even number in place.

.. ordering::

    nums = [3, 4, 7, 10]
    for i, n in enumerate(nums):
        if n % 2 == 0:
            nums[i] = n * 2
    print(nums)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``list(enumerate(["x", "y"]))`` give?

        [x] [(0, 'x'), (1, 'y')] | Correct! Each item becomes a (counter, item) tuple.
        [ ] [(1, 'x'), (2, 'y')] | Incorrect. The default start is 0.
        [ ] ['x', 'y'] | Incorrect.
        [ ] {0: 'x', 1: 'y'} | Incorrect. That is dict(enumerate(...)).


    .. multichoice::

        In ``for a, b in enumerate(names):``, what is ``a``?

        [x] The counter | Correct! The counter always comes first.
        [ ] The name | Incorrect. That is b.
        [ ] The length of names | Incorrect.
        [ ] A tuple | Incorrect.


    .. multichoice::

        How do you make the counter start at 1?

        [x] ``enumerate(names, start=1)`` | Correct!
        [ ] ``enumerate(names) + 1`` | Incorrect. This is an error.
        [ ] ``enumerate(1, names)`` | Incorrect. The iterable comes first.
        [ ] ``enumerate(names[1:])`` | Incorrect. This skips the first item.


    .. multichoice::

        What does ``enumerate`` count when given a dictionary?

        [x] Its keys | Correct!
        [ ] Its values | Incorrect. Use d.values() for values.
        [ ] Its pairs | Incorrect. Use d.items() for pairs.
        [ ] Nothing, it is an error | Incorrect.


    .. multichoice::

        Which loop is the neatest way to get both the index and item of ``names``?

        [x] ``for i, name in enumerate(names):`` | Correct!
        [ ] ``for i in range(names):`` | Incorrect. range needs a number.
        [ ] ``for i, name in names:`` | Incorrect. names gives only one value per item.
        [ ] ``for name in enumerate(names):`` | Incorrect. name would be a tuple.


    .. multichoice::

        ``rolls = [6, 2, 6]``. What is ``[i for i, r in enumerate(rolls) if r == 6]``?

        [x] [0, 2] | Correct! The 6s are at index 0 and index 2.
        [ ] [6, 6] | Incorrect. The comprehension keeps i, not r.
        [ ] [1, 3] | Incorrect. Indexes start at 0.
        [ ] 2 | Incorrect.
