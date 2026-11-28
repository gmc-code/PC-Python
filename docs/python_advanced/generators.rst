==========================
Generators
==========================

See ref video at: https://www.youtube.com/watch?v=bD05uGo_sVI

| A **generator** produces values **one at a time**, only when they are asked for.
| A list stores every value in memory at once. A generator remembers only where it is up to, so it can handle huge (even endless) sequences.

----

Syntax Summary
==============

.. code-block:: python

    # Generator function: uses yield instead of return
    def count_up(limit):
        n = 1
        while n <= limit:
            yield n          # hand back one value, then pause here
            n += 1

    # Generator expression: like a list comprehension but with ( )
    squares = (x * x for x in range(5))

.. list-table::
    :widths: 32 36 32
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **Meaning**
    *   - ``yield value``
        - ``yield n * n``
        - Give back one value and pause
    *   - ``(expr for x in seq)``
        - ``(x * 2 for x in nums)``
        - Generator expression
    *   - ``(expr for x in seq if cond)``
        - ``(x for x in nums if x > 0)``
        - Generator expression with a filter
    *   - ``for v in gen:``
        - ``for sq in squares:``
        - Get every value in turn
    *   - ``next(gen)``
        - ``next(squares)``
        - Get just the next value
    *   - ``list(gen)``
        - ``list(count_up(3))``
        - ``[1, 2, 3]``: collect all values
    *   - ``sum(gen)`` / ``max(gen)``
        - ``sum(x * x for x in range(4))``
        - ``14``: brackets can be shared with the function
    *   - ``StopIteration``
        - ``next(gen)`` when it is finished
        - The error when there are no values left

.. admonition:: List vs generator
    :class: tip

    .. list-table::
        :widths: 30 35 35
        :header-rows: 1

        *   -
            - **List** ``[x * x for x in nums]``
            - **Generator** ``(x * x for x in nums)``
        *   - Memory
            - stores every value
            - stores one value at a time
        *   - Use again?
            - yes, as many times as you like
            - no, it is used up after one loop
        *   - Indexing ``[0]``
            - yes
            - no
        *   - ``len()``
            - yes
            - no

----

Generator via a for-loop
========================

| Python generators use the ``yield`` keyword.
| The code below uses a generator for square numbers.
| The generator object does not hold all the values it generates in memory, whereas a list does.

.. code-block:: python

    # I want to yield 'n * n' for each 'n' in nums
    nums = [1, 2, 3, 4, 5]


    def gen_squares(nums):
        for n in nums:
            yield n * n


    my_gen_squares = gen_squares(nums)

    for num in my_gen_squares:
        print(num, end=" ")

**Output:**

.. code-block:: text

    1 4 9 16 25 


Seeing how yield pauses
-----------------------

| Each call to ``next()`` runs the function until the next ``yield``, then stops.

.. code-block:: python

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

**Output:**

.. code-block:: text

      starting
    1
      carrying on
    2
      nearly done
    3
    No more values


----

Generator comprehension
=======================

| Generator comprehension looks just like list comprehension but uses parentheses ``()`` rather than square brackets ``[]``.

.. py:function:: new_generator = (expression for item in iterable)

    :param expression: the item variable only (e.g. x) or any expression such as one that uses the item variable (e.g. x * x).
    :param item:  a variable.
    :param iterable: iterable objects like strings, lists, dictionaries, range function and others.

| The code below is a generator for square numbers.

.. code-block:: python

    # I want to yield 'n * n' for each 'n' in nums
    nums = [1, 2, 3, 4, 5]

    my_gen_squares = (x * x for x in nums)

    for num in my_gen_squares:
        print(num, end=" ")

**Output:**

.. code-block:: text

    1 4 9 16 25 


A generator is used up after one loop
-------------------------------------

.. code-block:: python

    evens = (n for n in range(10) if n % 2 == 0)
    print(list(evens))
    print(list(evens))       # already used up

**Output:**

.. code-block:: text

    [0, 2, 4, 6, 8]
    []


----

Worked examples
===============

Example: Countdown generator
----------------------------

.. code-block:: python

    def countdown(start):
        while start > 0:
            yield start
            start -= 1

    for n in countdown(5):
        print(n, end=" ")
    print("Lift off!")

**Output:**

.. code-block:: text

    5 4 3 2 1 Lift off!


Example: Endless generator with a stop
--------------------------------------

| A generator can go on forever, because it only makes the next value when asked.

.. code-block:: python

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

**Output:**

.. code-block:: text

    7 14 21 28 35 42 49 


Example: Fibonacci numbers
--------------------------

.. code-block:: python

    def fibonacci(count):
        a, b = 0, 1
        for _ in range(count):
            yield a
            a, b = b, a + b

    print(list(fibonacci(10)))

**Output:**

.. code-block:: text

    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


Example: Totals without building a list
---------------------------------------

.. code-block:: python

    print(sum(n * n for n in range(1, 101)))
    print(max(len(w) for w in ["cat", "giraffe", "emu"]))
    print(any(t > 35 for t in [28, 31, 37, 30]))

**Output:**

.. code-block:: text

    338350
    7
    True


Example: Memory used by a list and a generator
----------------------------------------------

.. code-block:: python

    import sys

    big_list = [n for n in range(100000)]
    big_gen = (n for n in range(100000))

    print("List bytes:", sys.getsizeof(big_list) > 100000)
    print("Generator bytes:", sys.getsizeof(big_gen) < 500)

**Output:**

.. code-block:: text

    List bytes: True
    Generator bytes: True


.. admonition:: Common mistakes
    :class: warning

    - Using ``return`` instead of ``yield``: the function stops after one value.
    - Trying to loop over the same generator twice. Make a new one, or use a list.
    - Using ``[ ]`` when you meant ``( )``: square brackets make a list, not a generator.
    - ``gen[0]`` and ``len(gen)`` do not work on generators.

| Download all the worked examples on this page as one file: :download:`generators_examples.py <files/generators_examples.py>`


----

Practice
========

.. admonition:: Tasks

    1. Use a generator comprehension to produce the first 5 cubic numbers.
    2. Use a generator comprehension to get the value of (x ** 2 + 2 * x + 1) for each x from 1 to 5.
    3. Write a generator function ``evens(limit)`` that yields the even numbers from 0 up to ``limit``.
    4. Use ``sum()`` with a generator expression to add up the odd numbers from 1 to 99.

Fill in the code
----------------

.. fillin::

    # A generator function for the numbers 1 to 3
    def one_two_three():
        @@yield@@ 1
        yield 2
        yield 3

    # A generator expression of doubled numbers
    doubles = @@(@@n * 2 for n in range(5)@@)@@

    # Get just the next value from doubles
    first = @@next@@(doubles)

.. fillin::

    gen = (x * x for x in [2, 3, 4])
    print(next(gen))          # @@4@@
    print(next(gen))          # @@9@@
    print(next(gen))          # @@16@@
    print(sum(n for n in range(5)))   # @@10@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the items into the gaps to complete the generator.
    :show-code:

    def squares_up_to(limit):
        n = 1
        @@while@@ n * n <= limit:
            @@yield@@ n * n
            n += 1

    print(@@list@@(squares_up_to(30)))
    total = @@sum@@(x for x in squares_up_to(30))
    print(total)

Code ordering
-------------

**Example 1:** A generator function that yields even numbers.

.. ordering::

    def evens(limit):
        for n in range(0, limit + 1, 2):
            yield n
    for e in evens(8):
        print(e)

----

**Example 2:** Use next() to take values one at a time.

.. ordering::

    letters = (ch for ch in "abc")
    print(next(letters))
    print(next(letters))
    print(next(letters))

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which keyword turns a function into a generator?

        [x] ``yield`` | Correct!
        [ ] ``return`` | Incorrect. return ends the function.
        [ ] ``generate`` | Incorrect. There is no generate keyword.
        [ ] ``async`` | Incorrect.


    .. multichoice::

        Which of these makes a generator?

        [x] ``(x * 2 for x in nums)`` | Correct! Round brackets make a generator expression.
        [ ] ``[x * 2 for x in nums]`` | Incorrect. That is a list comprehension.
        [ ] ``{x * 2 for x in nums}`` | Incorrect. That is a set comprehension.
        [ ] ``x * 2 for x in nums`` | Incorrect. It needs brackets.


    .. multichoice::

        ``g = (n for n in range(3))``. What does ``next(g)`` give the first time?

        [x] 0 | Correct!
        [ ] 1 | Incorrect. range(3) starts at 0.
        [ ] [0, 1, 2] | Incorrect. next() gives one value.
        [ ] Error | Incorrect.


    .. multichoice::

        ``g = (n for n in range(3))``. You run ``list(g)`` twice. What is the second result?

        [x] [] | Correct! A generator is used up after one pass.
        [ ] [0, 1, 2] | Incorrect. The values have already been used.
        [ ] Error | Incorrect.
        [ ] None | Incorrect.


    .. multichoice::

        What is the main advantage of a generator over a list?

        [x] It uses much less memory because it makes values one at a time | Correct!
        [ ] It can be indexed | Incorrect. Generators cannot be indexed.
        [ ] It can be looped over many times | Incorrect.
        [ ] It sorts the values | Incorrect.


    .. multichoice::

        What error happens when ``next()`` is called on a finished generator?

        [x] StopIteration | Correct!
        [ ] IndexError | Incorrect.
        [ ] ValueError | Incorrect.
        [ ] KeyError | Incorrect.


    .. multichoice::

        What does ``sum(x * x for x in range(1, 4))`` give?

        [x] 14 | Correct! 1 + 4 + 9.
        [ ] 9 | Incorrect.
        [ ] 6 | Incorrect. That would be sum(x for x in range(1, 4)).
        [ ] Error | Incorrect. The generator can share the brackets of sum().
