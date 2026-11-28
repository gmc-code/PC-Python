==========================
Set Comprehensions
==========================

See ref video at: https://www.youtube.com/watch?v=1bwCstN0pFs

| A **set comprehension** builds a new set in one line using curly brackets ``{ }``.
| Because it makes a set, **duplicates are removed automatically** and the order is not kept.

----

Syntax Summary
==============

.. code-block:: python

    new_set = {expression for item in iterable}
    new_set = {expression for item in iterable if condition}
    new_set = {expression for outer in iterable for item in outer}

.. list-table::
    :widths: 42 28 30
    :header-rows: 1

    *   - **Comprehension**
        - **Same as a loop doing...**
        - **Result**
    *   - ``{n for n in [1, 1, 2]}``
        - ``s.add(n)``
        - ``{1, 2}``
    *   - ``{n * n for n in range(4)}``
        - ``s.add(n * n)``
        - ``{0, 1, 4, 9}``
    *   - ``{int(s) for s in ["2", "2", "3"]}``
        - convert each item
        - ``{2, 3}``
    *   - ``{w.lower() for w in words}``
        - tidy text, remove repeats
        - unique lowercase words
    *   - ``{n for n in range(10) if n % 2 == 0}``
        - add only when the test is True
        - ``{0, 2, 4, 6, 8}``
    *   - ``{a for pair in nums for a in pair}``
        - nested loops
        - every value from the inner lists
    *   - ``{len(w) for w in words}``
        - store each length
        - the different word lengths
    *   - ``set()``
        -
        - an empty set (``{}`` is an empty dictionary)

.. admonition:: Brackets decide the type
    :class: tip

    - ``[x for x in data]`` → list (keeps order and duplicates)
    - ``{x for x in data}`` → set (no duplicates, no order)
    - ``{x: len(x) for x in data}`` → dictionary (has a colon)
    - ``(x for x in data)`` → generator

----

Set comprehension without condition
===================================

| Python sets are not ordered.
| Duplicate items are automatically removed.
| Sets can only contain immutable objects like integers, floats, strings and tuples.
| Sets cannot contain lists, dictionaries or other sets.
| Basic uses include membership testing, eliminating duplicate entries and mathematical operations like union, intersection, and difference.
| To create an empty set use: ``set()``.
| Empty sets can't be created using ``{ }``, since that creates an empty dictionary instead.

.. py:function:: new_set = {expression for item in iterable}

    :param expression: the item variable only (e.g. x) or any expression such as one that uses the item variable (e.g. x * x).
    :param item:  a variable.
    :param iterable: iterable objects like strings, lists, dictionaries, range function and others.

| A set comprehension consists of braces (or "curly brackets") ``{ }`` containing an expression followed by a for clause.
| The result will be a new set created by evaluating the expression in the context of the for clause.

Removing duplicates
-------------------

.. code-block:: python

    nums = [1, 2, 3, 1, 2, 3]
    my_set_comprehension = {n for n in nums}
    print(my_set_comprehension)

**Output:**

.. code-block:: text

    {1, 2, 3}


Converting and removing duplicates
----------------------------------

| The code below converts the number strings to integers while eliminating duplicate entries.

.. code-block:: python

    str_nums = ['2', '2', '3', '3', '3', '6', '6', '7', '7', '8']
    num_set = {int(num) for num in str_nums}
    print(num_set)

**Output:**

.. code-block:: text

    {2, 3, 6, 7, 8}


Consistent capitalisation
-------------------------

| The code below creates consistent capitalisation, while removing duplicates. ``sorted()`` shows the result in order.

.. code-block:: python

    names = ['tom', 'ted', 'tony', 'TOM', 'TONY']
    names_set = {n.capitalize() for n in names}
    print(sorted(names_set))

**Output:**

.. code-block:: text

    ['Ted', 'Tom', 'Tony']


Getting one value from each nested list
---------------------------------------

| The code below makes a set of the second number (the y value) in each nested list.
| In the comprehension, ``xy`` gets each of the nested lists in turn, starting with ``[1, 4]``.
| Index 1, ``xy[1]``, gets the second number, e.g. ``4`` from ``[1, 4]``.

.. code-block:: python

    xycoords = [[1, 4], [2, 2], [3, 0], [4, 2]]
    y_set = {xy[1] for xy in xycoords}
    print(y_set)

**Output:**

.. code-block:: text

    {0, 2, 4}


Flattening nested lists
-----------------------

| The code below flattens the nested lists, while removing duplicates.
| Read it like two loops: ``for pair in nums`` then ``for a in pair``.

.. code-block:: python

    nums = [[1, 2], [2, 3], [3, 4], [4, 5]]
    flat_set = {a for pair in nums for a in pair}
    print(flat_set)

**Output:**

.. code-block:: text

    {1, 2, 3, 4, 5}


Getting the first word of each string
-------------------------------------

| The code below gets the car make (the first word) from each make and model.

.. code-block:: python

    cars = ['Toyota Prius', 'Mazda CX-5', 'Tesla Model 3', 'Tesla Model Y']
    makes = {c.split()[0] for c in cars}
    print(sorted(makes))

**Output:**

.. code-block:: text

    ['Mazda', 'Tesla', 'Toyota']


----

Set comprehension with condition
================================

.. py:function:: new_set = {expression for item in iterable if condition}

    :param expression: the item variable only (e.g. x) or any expression such as one that uses the item variable (e.g. x * x).
    :param item:  a variable.
    :param iterable: iterable objects like strings, lists, dictionaries, range function and others.
    :param condition: any condition.

| In the code below, the set comprehension uses the range function with a condition filter.
| ``i % 2 == 0`` checks if the remainder from dividing by 2 is 0.

.. code-block:: python

    evens = {i for i in range(10) if i % 2 == 0}
    print(evens)

**Output:**

.. code-block:: text

    {0, 2, 4, 6, 8}


Initials from two-word names
----------------------------

| Only names with exactly two words are used. The first letter of each word makes the initials.

.. code-block:: python

    names = ['Ava Brown', 'Kai', 'Mia Nguyen', 'Leo Smith', 'Ava Brown']
    inits = {n.split()[0][0] + n.split()[1][0] for n in names if len(n.split()) == 2}
    print(sorted(inits))

**Output:**

.. code-block:: text

    ['AB', 'LS', 'MN']


Unique long words
-----------------

.. code-block:: python

    sentence = "The cat sat on the mat while the other cat slept"
    long_words = {w.lower() for w in sentence.split() if len(w) > 3}
    print(sorted(long_words))

**Output:**

.. code-block:: text

    ['other', 'slept', 'while']


----

More worked examples
====================

Example: Vowels used in a word
------------------------------

.. code-block:: python

    word = "education"
    vowels_used = {ch for ch in word if ch in "aeiou"}
    print(sorted(vowels_used), len(vowels_used))

**Output:**

.. code-block:: text

    ['a', 'e', 'i', 'o', 'u'] 5


Example: Different word lengths
-------------------------------

.. code-block:: python

    animals = ["cat", "dog", "emu", "koala", "wombat", "quokka"]
    lengths = {len(a) for a in animals}
    print(sorted(lengths))

**Output:**

.. code-block:: text

    [3, 5, 6]


Example: Loop vs comprehension
------------------------------

.. code-block:: python

    marks = [56, 72, 56, 90, 72, 81]

    passes_loop = set()
    for m in marks:
        if m >= 60:
            passes_loop.add(m)

    passes_comp = {m for m in marks if m >= 60}

    print(sorted(passes_loop))
    print(passes_loop == passes_comp)

**Output:**

.. code-block:: text

    [72, 81, 90]
    True


Example: Combining with set operations
--------------------------------------

.. code-block:: python

    class_a = ["Ava", "Ben", "Cara", "Ben"]
    class_b = ["cara", "dev", "AVA"]

    a = {n.lower() for n in class_a}
    b = {n.lower() for n in class_b}
    print("In both classes:", sorted(a & b))
    print("Only in class A:", sorted(a - b))

**Output:**

.. code-block:: text

    In both classes: ['ava', 'cara']
    Only in class A: ['ben']


.. admonition:: Common mistakes
    :class: warning

    - Expecting the set to keep the original order. Use ``sorted()`` to display it in order.
    - Writing ``{}`` for an empty set; it makes a dictionary.
    - Putting a list inside a set: ``{[1, 2] for x in range(2)}`` is a ``TypeError``. Use a tuple ``(1, 2)``.
    - Using a set when you need to keep duplicates. Use a list comprehension instead.

| Download all the worked examples on this page as one file: :download:`set_comprehensions_examples.py <files/set_comprehensions_examples.py>`


----

Practice
========

.. admonition:: Tasks

    1. Use a set comprehension with the range function to create {7, 8, 9}.
    2. Use a set comprehension with the range function to create {2, 4, 6, 8}.
    3. Use a set comprehension to get the unique first letters of ``["apple", "avocado", "banana", "cherry", "blueberry"]``.
    4. Use a set comprehension to get the unique remainders of the numbers 1 to 20 divided by 3.

Fill in the code
----------------

.. fillin::

    # Unique numbers from the list
    unique = {n @@for@@ n in [3, 3, 5, 5, 7]}

    # Squares of 1 to 4
    squares = {n @@*@@ n for n in range(1, 5)}

    # Only the odd numbers below 10
    odds = {n for n in range(10) @@if@@ n % 2 == 1}

    # An empty set
    empty = @@set@@()

.. fillin::

    print(len({x for x in "banana"}))          # @@3@@
    print(len({n % 3 for n in range(10)}))     # @@3@@
    print(sum({n * 2 for n in [1, 1, 2]}))     # @@6@@
    print(len({w[0] for w in ["ant", "ape", "bee"]}))  # @@2@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the items into the gaps to complete the set comprehensions.
    :show-code:

    words = ["Hello", "hello", "World", "python", "PYTHON"]
    unique = @@{@@w.lower() for w in words@@}@@
    starts = {w[0] @@for@@ w in unique}
    long = {w for w in unique @@if@@ len(w) > 5}
    print(sorted(unique), sorted(starts), long)

Code ordering
-------------

**Example 1:** Get the unique even squares from 1 to 10.

.. ordering::

    numbers = range(1, 11)
    even_squares = {n * n for n in numbers if n % 2 == 0}
    print(sorted(even_squares))

----

**Example 2:** The same task with a loop.

.. ordering::

    even_squares = set()
    for n in range(1, 11):
        if n % 2 == 0:
            even_squares.add(n * n)
    print(sorted(even_squares))

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``{n for n in [4, 4, 5]}`` give?

        [x] {4, 5} | Correct! Duplicates are removed.
        [ ] {4, 4, 5} | Incorrect. Sets cannot hold duplicates.
        [ ] [4, 5] | Incorrect. Curly brackets make a set.
        [ ] {4: 4, 5: 5} | Incorrect. There is no colon, so it is not a dictionary.


    .. multichoice::

        Which brackets make a set comprehension?

        [x] ``{ }`` without a colon | Correct!
        [ ] ``[ ]`` | Incorrect. That is a list comprehension.
        [ ] ``( )`` | Incorrect. That is a generator.
        [ ] ``{ }`` with a colon | Incorrect. That is a dictionary comprehension.


    .. multichoice::

        What does ``{i for i in range(6) if i % 2 == 0}`` give?

        [x] {0, 2, 4} | Correct!
        [ ] {0, 2, 4, 6} | Incorrect. range(6) stops at 5.
        [ ] {1, 3, 5} | Incorrect. These are the odd numbers.
        [ ] {2, 4} | Incorrect. 0 is even too.


    .. multichoice::

        What is ``len({ch for ch in "mississippi"})``?

        [x] 4 | Correct! The unique letters are m, i, s and p.
        [ ] 11 | Incorrect. That is the length of the word.
        [ ] 3 | Incorrect.
        [ ] 5 | Incorrect.


    .. multichoice::

        ``nums = [[1, 2], [2, 3]]``. What is ``{a for pair in nums for a in pair}``?

        [x] {1, 2, 3} | Correct! The nested lists are flattened and duplicates removed.
        [ ] {[1, 2], [2, 3]} | Incorrect. Sets cannot hold lists.
        [ ] {1, 2, 2, 3} | Incorrect. Duplicates are removed.
        [ ] {(1, 2), (2, 3)} | Incorrect.


    .. multichoice::

        Why might ``print({"b", "a", "c"})`` show the items in a different order?

        [x] Sets do not keep any order | Correct! Use sorted() to display them in order.
        [ ] Python sorts sets backwards | Incorrect.
        [ ] It is a bug | Incorrect.
        [ ] Strings are stored as numbers | Incorrect.


    .. multichoice::

        Which comprehension gives the unique lowercase versions of the words in ``words``?

        [x] ``{w.lower() for w in words}`` | Correct!
        [ ] ``[w.lower() for w in words]`` | Incorrect. A list keeps duplicates.
        [ ] ``{w for w in words.lower()}`` | Incorrect. A list has no lower() method.
        [ ] ``{lower(w) for w in words}`` | Incorrect. lower is a method, not a function.
