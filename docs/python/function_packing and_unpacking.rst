================================
Function packing and unpacking
================================

| The asterisk ``*`` can do two jobs with functions:

- **Packing**: in a function **definition**, ``*args`` collects any number of arguments into one tuple.
- **Unpacking**: in a function **call**, ``*my_list`` spreads a list or tuple out into separate arguments.

----

Syntax Summary
==============

.. list-table::
    :widths: 30 35 35
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **What it does**
    *   - ``def f(*args):``
        - ``def total(*nums):``
        - Packs all the arguments into a tuple called ``nums``
    *   - ``def f(a, *args):``
        - ``def greet(greeting, *names):``
        - First argument goes to ``greeting``; the rest are packed into ``names``
    *   - ``f(*sequence)``
        - ``area(*sizes)``
        - Unpacks ``sizes`` into separate arguments
    *   - ``f(*a, *b)``
        - ``total(*list1, *list2)``
        - Unpacks several sequences one after the other
    *   - ``print(*sequence)``
        - ``print(*[1, 2, 3])``
        - Prints the items separated by spaces: ``1 2 3``
    *   - ``(5,)``
        - ``vals = (5,)``
        - A tuple with one item needs a trailing comma

.. admonition:: Packing or unpacking?
    :class: tip

    - ``*`` next to a **parameter** in ``def`` → **packing** (many values into one tuple).
    - ``*`` next to an **argument** in a call → **unpacking** (one sequence into many values).
    - ``args`` is just a name. ``*numbers`` or ``*names`` work the same way and are often clearer.

----

Packing arguments of a function
===============================

| When a function has a parameter preceded by an asterisk \*, it can accept a variable number of arguments.
| Pass zero, one, or more arguments to the \*args parameter.
| The arguments are packed into a tuple.

.. code-block:: python

    def polygon_perimeter(*args):
        return sum(args)

    perimeter = polygon_perimeter(3, 4, 5, 6)
    print(perimeter)

**Output:**

.. code-block:: text

    18


| Seeing the packed tuple:

.. code-block:: python

    def show(*args):
        print(args, type(args))

    show(1, 2, 3)
    show("a")
    show()

**Output:**

.. code-block:: text

    (1, 2, 3) <class 'tuple'>
    ('a',) <class 'tuple'>
    () <class 'tuple'>


Example: Average of any number of scores
----------------------------------------

.. code-block:: python

    def average(*scores):
        if len(scores) == 0:
            return 0
        return sum(scores) / len(scores)

    print(average(80, 90))
    print(average(55, 60, 75, 90))
    print(average())

**Output:**

.. code-block:: text

    85.0
    70.0
    0


Example: Normal parameter plus ``*args``
----------------------------------------

.. code-block:: python

    def greet(greeting, *names):
        for name in names:
            print(greeting, name)

    greet("Hello", "Ava", "Ben", "Cara")

**Output:**

.. code-block:: text

    Hello Ava
    Hello Ben
    Hello Cara


----

Unpacking for a function
========================

| The function below, tri_perimeter, requires 3 arguments, (a, b, c).
| The list, sides, can be passed to the function by unpacking the list using \*sides.

.. code-block:: python

    def tri_perimeter(a, b, c):
        return a + b + c

    sides = [7, 12, 13]
    perimeter = tri_perimeter(*sides)
    print(perimeter)

**Output:**

.. code-block:: text

    32


| Without the ``*``, the whole list is passed as **one** argument and Python gives a ``TypeError``,
| because ``tri_perimeter`` needs three arguments.

Example: Unpacking a tuple of sizes
-----------------------------------

.. code-block:: python

    def box_volume(length, width, height):
        return length * width * height

    box = (4, 3, 2)
    print(box_volume(*box))

**Output:**

.. code-block:: text

    24


----

Combining unpacking and packing for a function
==============================================

| The three lists are unpacked and passed to the function, which packs them into one tuple.
| A tuple is printed that contains the args and the result.

.. code-block:: python

    def sum_all(*args):
        result = 0
        for x in args:
            result += x
        return args, result

    list1 = [1, 2, 3]
    list2 = [4, 5]
    list3 = [6, 7, 8, 9]

    print(sum_all(*list1, *list2, *list3))

**Output:**

.. code-block:: text

    ((1, 2, 3, 4, 5, 6, 7, 8, 9), 45)


----

Built in functions: unpacking with more than one value
======================================================

| The range function below can take two values, the start and stop values.
| The **for-loop** code below would normally look like: **for x in range(0, 5)**.
| The unpacking operator, \*, can be used to unpack the variable vals, so that the tuple (0, 5) is turned into 2 separate arguments, 0 and 5, instead of staying as the single tuple (0, 5).

.. code-block:: python

    vals = (0, 5)
    for x in range(*vals):
        print(x, end=", ")

**Output:**

.. code-block:: text

    0, 1, 2, 3, 4, 


| The code below runs as if the arguments to the range function were 0, 5 and 2.

.. code-block:: python

    vals = (0, 5, 2)
    for x in range(*vals):
        print(x, end=", ")

**Output:**

.. code-block:: text

    0, 2, 4, 


Unpacking into ``print()``
--------------------------

.. code-block:: python

    colours = ["red", "green", "blue"]
    print(colours)
    print(*colours)
    print(*colours, sep=" | ")

**Output:**

.. code-block:: text

    ['red', 'green', 'blue']
    red green blue
    red | green | blue


----

Built in functions: unpacking with just one value
=================================================

| For tuples with just one value, a trailing comma is required, e.g. ``(5,)``.
| Without the comma, ``(5)`` is just the number 5 in brackets, and ``*5`` gives an error.

.. code-block:: python

    vals = (5, )
    for x in range(*vals):
        print(x, end=", ")

**Output:**

.. code-block:: text

    0, 1, 2, 3, 4, 


.. admonition:: Common mistakes
    :class: warning

    - Forgetting the ``*`` in a call: ``tri_perimeter(sides)`` passes one list, not three numbers.
    - Unpacking the wrong number of values: ``tri_perimeter(*[1, 2])`` is a ``TypeError``.
    - Writing ``(5)`` instead of ``(5,)`` for a one-item tuple.

| Download all the worked examples on this page as one file: :download:`function_packing_and_unpacking_examples.py <pythonfiles/function_packing_and_unpacking_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    # Accept any number of prices
    def total(@@*@@prices):
        return sum(prices)

    # Pass the list items as separate arguments
    sizes = [2, 3, 4]
    print(volume(@@*sizes@@))

    # A tuple with one value
    one = (7@@,@@)

.. fillin::

    def count_args(*args):
        return len(args)

    print(count_args(1, 2, 3))         # @@3@@
    print(count_args())                # @@0@@
    print(count_args(*[5, 6]))         # @@2@@
    print(count_args([5, 6]))          # @@1@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the items into the gaps to complete the program.
    :show-code:

    def biggest(@@*numbers@@):
        best = numbers[0]
        for n in numbers:
            if n > best:
                best = n
        @@return@@ best

    marks = [56, 91, 73]
    print(biggest(@@*marks@@))

Code ordering
-------------

**Example 1:** Pack any number of arguments and add them up.

.. ordering::

    def add_all(*numbers):
        total = 0
        for n in numbers:
            total += n
        return total
    print(add_all(2, 4, 6))

----

**Example 2:** Unpack a list into a function call.

.. ordering::

    def rect_area(length, width):
        return length * width
    sides = [5, 3]
    print(rect_area(*sides))

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        In ``def f(*args):``, what type is ``args``?

        [x] tuple | Correct! The arguments are packed into a tuple.
        [ ] list | Incorrect. ``*args`` makes a tuple.
        [ ] dict | Incorrect.
        [ ] int | Incorrect.


    .. multichoice::

        ``def add(*nums): return sum(nums)``. What is ``add(1, 2, 3, 4)``?

        [x] 10 | Correct!
        [ ] 4 | Incorrect. That is the number of arguments.
        [ ] (1, 2, 3, 4) | Incorrect. The function returns the sum.
        [ ] Error | Incorrect.


    .. multichoice::

        ``def area(l, w): return l * w`` and ``s = [3, 5]``. Which call works?

        [x] ``area(*s)`` | Correct! ``*s`` unpacks to area(3, 5).
        [ ] ``area(s)`` | Incorrect. This passes one list, so w is missing.
        [ ] ``area(**s)`` | Incorrect. ``**`` is for dictionaries.
        [ ] ``area(s*)`` | Incorrect. The * goes before the name.


    .. multichoice::

        What does ``print(*[1, 2, 3])`` display?

        [x] 1 2 3 | Correct! The items are printed as separate values.
        [ ] [1, 2, 3] | Incorrect. That is print([1, 2, 3]).
        [ ] 123 | Incorrect. print adds spaces between values.
        [ ] 6 | Incorrect.


    .. multichoice::

        Which is a tuple containing only the number 5?

        [x] ``(5,)`` | Correct! The comma makes it a tuple.
        [ ] ``(5)`` | Incorrect. This is just the number 5.
        [ ] ``[5]`` | Incorrect. This is a list.
        [ ] ``{5}`` | Incorrect. This is a set.


    .. multichoice::

        ``vals = (1, 10, 3)``. What numbers does ``range(*vals)`` produce?

        [x] 1, 4, 7 | Correct! It is range(1, 10, 3).
        [ ] 1, 10, 3 | Incorrect.
        [ ] 0 to 9 | Incorrect.
        [ ] Error | Incorrect. range can be given unpacked values.


    .. multichoice::

        In ``def greet(greeting, *names):``, calling ``greet("Hi", "Ava", "Ben")`` makes ``names`` equal to...

        [x] ("Ava", "Ben") | Correct!
        [ ] ("Hi", "Ava", "Ben") | Incorrect. "Hi" goes to greeting.
        [ ] "Ava" | Incorrect. All the extra arguments are packed.
        [ ] ["Ava", "Ben"] | Incorrect. It is a tuple.
