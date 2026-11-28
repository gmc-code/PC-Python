==========================
Compound assignment
==========================

| **Assignment** operators store values in variables.
| **Compound assignment** operators combine a maths operator with ``=`` as a shorthand.
| ``score += 5`` means "add 5 to score", the same as ``score = score + 5``.

----

Syntax Summary
==============

.. list-table::
    :widths: 15 20 35 30
    :header-rows: 1

    *   - **Operator**
        - **Example**
        - **Same as**
        - **If x was 9, x becomes**
    *   - ``=``
        - ``x = 9``
        - ``x = 9``
        - ``9``
    *   - ``+=``
        - ``x += 2``
        - ``x = x + 2``
        - ``11``
    *   - ``-=``
        - ``x -= 2``
        - ``x = x - 2``
        - ``7``
    *   - ``*=``
        - ``x *= 2``
        - ``x = x * 2``
        - ``18``
    *   - ``/=``
        - ``x /= 2``
        - ``x = x / 2``
        - ``4.5``
    *   - ``//=``
        - ``x //= 2``
        - ``x = x // 2``
        - ``4``
    *   - ``%=``
        - ``x %= 2``
        - ``x = x % 2``
        - ``1``
    *   - ``**=``
        - ``x **= 2``
        - ``x = x ** 2``
        - ``81``

.. admonition:: Remember
    :class: tip

    - The variable must already exist before you use ``+=``.
    - ``+=`` also works with strings (joins) and lists (adds items).
    - Python has no ``++`` operator. Use ``count += 1``.

----

Each operator in action
=======================

| Each line resets ``a`` back to 9 so you can see each operator on its own.

.. code-block:: python

    a = 9
    b = 2
    a += b; print(a); a = 9
    a -= b; print(a); a = 9
    a *= b; print(a); a = 9
    a /= b; print(a); a = 9
    a //= b; print(a); a = 9
    a %= b; print(a); a = 9
    a **= b; print(a); a = 9

**Output:**

.. code-block:: text

    11
    7
    18
    4.5
    4
    1
    81


----

Counters and totals
===================

| ``+=`` is used all the time in loops to **count** things or keep a running **total**.

.. code-block:: python

    prices = [4.50, 3.20, 6.00]

    total = 0
    count = 0
    for price in prices:
        total += price
        count += 1

    print("Items:", count)
    print("Total: $", total)

**Output:**

.. code-block:: text

    Items: 3
    Total: $ 13.7


Example: Game score and lives
-----------------------------

.. code-block:: python

    score = 0
    lives = 3

    score += 100      # collected a coin
    score += 250      # beat an enemy
    lives -= 1        # hit a spike
    score *= 2        # double points bonus

    print("Score:", score)
    print("Lives:", lives)

**Output:**

.. code-block:: text

    Score: 700
    Lives: 2


Example: Countdown
------------------

.. code-block:: python

    timer = 5
    while timer > 0:
        print(timer)
        timer -= 1
    print("Lift off!")

**Output:**

.. code-block:: text

    5
    4
    3
    2
    1
    Lift off!


Example: Doubling
-----------------

.. code-block:: python

    bacteria = 1
    for hour in range(5):
        bacteria *= 2
    print("Bacteria after 5 hours:", bacteria)

**Output:**

.. code-block:: text

    Bacteria after 5 hours: 32


----

``+=`` with strings and lists
=============================

.. code-block:: python

    message = "Hello"
    message += " world"
    message += "!"
    print(message)

    stars = ""
    for i in range(4):
        stars += "*"
        print(stars)

    fruit = ["apple"]
    fruit += ["pear", "kiwi"]
    print(fruit)

**Output:**

.. code-block:: text

    Hello world!
    *
    **
    ***
    ****
    ['apple', 'pear', 'kiwi']


.. admonition:: Common mistakes
    :class: warning

    - ``total =+ 5`` sets total to ``+5``. The ``+`` must come **before** the ``=``.
    - Using ``count += 1`` before ``count = 0`` gives a ``NameError``.
    - ``x /= 2`` always makes ``x`` a float.

| Download all the worked examples on this page as one file: :download:`operators_compound_assignment_examples.py <pythonfiles/operators_compound_assignment_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    # Add 10 to points
    points @@+=@@ 10

    # Take 1 away from lives
    lives @@-=@@ 1

    # Double the money
    money @@*=@@ 2

    # Add one to the counter
    count += @@1@@

.. fillin::

    x = 10
    x += 5
    print(x)    # @@15@@
    x -= 3
    print(x)    # @@12@@
    x *= 2
    print(x)    # @@24@@
    x //= 5
    print(x)    # @@4@@
    x **= 2
    print(x)    # @@16@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the operators into the gaps to complete the shopping total program.
    :show-code:

    total @@=@@ 0
    items = 0
    for price in [3, 5, 2]:
        total @@+=@@ price
        items @@+=@@ 1
    total @@-=@@ 1
    total @@*=@@ 2
    print(items, total)

Code ordering
-------------

**Example 1:** Add up the numbers 1 to 5.

.. ordering::

    total = 0
    for number in range(1, 6):
        total += number
    print(total)

----

**Example 2:** Count down from 3.

.. ordering::

    count = 3
    while count > 0:
        print(count)
        count -= 1
    print("Go!")

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``score += 3`` mean?

        [x] ``score = score + 3`` | Correct!
        [ ] ``score = 3`` | Incorrect. += adds to the current value.
        [ ] ``score == score + 3`` | Incorrect. That is a comparison.
        [ ] ``score = 3 + 3`` | Incorrect.


    .. multichoice::

        ``x = 7`` then ``x -= 2``. What is ``x``?

        [x] 5 | Correct!
        [ ] 9 | Incorrect. -= subtracts.
        [ ] 2 | Incorrect.
        [ ] -2 | Incorrect.


    .. multichoice::

        ``x = 3`` then ``x *= 4``. What is ``x``?

        [x] 12 | Correct!
        [ ] 7 | Incorrect. That would be +=.
        [ ] 81 | Incorrect. That would be ``**=`` 4.
        [ ] 34 | Incorrect.


    .. multichoice::

        ``x = 10`` then ``x /= 4``. What is ``x``?

        [x] 2.5 | Correct! /= always gives a float.
        [ ] 2 | Incorrect. That would be //=.
        [ ] 40 | Incorrect.
        [ ] 6 | Incorrect.


    .. multichoice::

        What is the correct way to add 1 to ``count``?

        [x] ``count += 1`` | Correct!
        [ ] ``count++`` | Incorrect. Python has no ++ operator.
        [ ] ``count =+ 1`` | Incorrect. This sets count to +1.
        [ ] ``count + 1`` | Incorrect. This works out a value but does not store it.


    .. multichoice::

        ``word = "ab"`` then ``word += "c"``. What is ``word``?

        [x] "abc" | Correct! += joins strings.
        [ ] "c" | Incorrect.
        [ ] "ab c" | Incorrect. No space is added.
        [ ] Error | Incorrect. += works with strings.


    .. multichoice::

        What happens if you run ``total += 5`` before ``total`` has been given a value?

        [x] NameError | Correct! The variable must exist first.
        [ ] total becomes 5 | Incorrect.
        [ ] total becomes 0 | Incorrect.
        [ ] Nothing happens | Incorrect.


    .. multichoice::

        ``x = 17`` then ``x %= 5``. What is ``x``?

        [x] 2 | Correct! The remainder of 17 divided by 5 is 2.
        [ ] 3 | Incorrect. That would be //=.
        [ ] 3.4 | Incorrect. That would be /=.
        [ ] 85 | Incorrect.
