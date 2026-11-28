==========================
Logical operators
==========================

| **Logical** operators combine two or more conditions into one.
| They let a program ask questions like "is it the weekend **and** sunny?" or "is the user a teacher **or** an admin?"

----

Syntax Summary
==============

.. list-table::
    :widths: 12 38 25 25
    :header-rows: 1

    *   - **Operator**
        - **Gives True when...**
        - **Example**
        - **Result**
    *   - ``and``
        - **both** conditions are True
        - ``5 > 2 and 3 > 1``
        - ``True``
    *   - ``or``
        - **at least one** condition is True
        - ``5 > 9 or 3 > 1``
        - ``True``
    *   - ``not``
        - the condition is False (it flips the value)
        - ``not 5 > 2``
        - ``False``

.. admonition:: Truth tables
    :class: tip

    .. list-table::
        :widths: 20 20 20 20
        :header-rows: 1

        *   - **A**
            - **B**
            - **A and B**
            - **A or B**
        *   - True
            - True
            - True
            - True
        *   - True
            - False
            - False
            - True
        *   - False
            - True
            - False
            - True
        *   - False
            - False
            - False
            - False

    ``not True`` is ``False`` and ``not False`` is ``True``.

.. admonition:: Order: ``not`` then ``and`` then ``or``
    :class: note

    Python works out ``not`` first, then ``and``, then ``or``.
    Use brackets to make your meaning clear: ``(a or b) and c``.

----

Using ``and``
=============

.. code-block:: python

    age = 15
    has_ticket = True

    can_enter = age >= 12 and has_ticket
    print("Can enter:", can_enter)

    # Both parts must be True
    print(True and True)
    print(True and False)

**Output:**

.. code-block:: text

    Can enter: True
    True
    False


Example: Checking a range
-------------------------

.. code-block:: python

    mark = 75
    if mark >= 70 and mark < 85:
        print("Grade B")

**Output:**

.. code-block:: text

    Grade B


----

Using ``or``
============

.. code-block:: python

    day = "Saturday"
    is_weekend = day == "Saturday" or day == "Sunday"
    print("Weekend:", is_weekend)

    print(False or True)
    print(False or False)

**Output:**

.. code-block:: text

    Weekend: True
    True
    False


.. admonition:: Common mistake with ``or``
    :class: warning

    ``if day == "Saturday" or "Sunday":`` is **always** True, because ``"Sunday"`` on its own is a non-empty string.
    You must repeat the comparison: ``if day == "Saturday" or day == "Sunday":``

----

Using ``not``
=============

.. code-block:: python

    is_raining = False

    if not is_raining:
        print("Let's go outside!")

    level = 2
    print(not level == 1)
    print(not (level > 1))

**Output:**

.. code-block:: text

    Let's go outside!
    True
    False


----

Combining operators
===================

.. code-block:: python

    score = 40
    user = "Anne"
    level = 2

    print(score > 10 and user == "Anne")
    print(score > 10 or level == 3)
    print(not (level == 1))
    print((score > 50 or level == 2) and user == "Anne")

**Output:**

.. code-block:: text

    True
    True
    True
    True


Example: Login check
--------------------

.. code-block:: python

    username = "admin"
    password = "pa55word"
    locked = False

    if username == "admin" and password == "pa55word" and not locked:
        print("Welcome back!")
    else:
        print("Login failed.")

**Output:**

.. code-block:: text

    Welcome back!


Example: Validating input
-------------------------

.. code-block:: python

    for guess in [0, 4, 11]:
        if guess < 1 or guess > 10:
            print(guess, "is out of range")
        else:
            print(guess, "is OK")

**Output:**

.. code-block:: text

    0 is out of range
    4 is OK
    11 is out of range

| Download all the worked examples on this page as one file: :download:`operators_logical_examples.py <pythonfiles/operators_logical_examples.py>`



----

Practice
========

Fill in the code
----------------

.. fillin::

    # Both must be true to ride
    can_ride = height >= 120 @@and@@ age >= 8

    # Either one gets a discount
    discount = is_student @@or@@ is_senior

    # Flip the value of is_finished
    still_going = @@not@@ is_finished

    # True if the number is outside 1 to 10
    bad = number < 1 @@or@@ number > 10

.. fillin::

    # Write True or False
    print(True and False)        # @@False@@
    print(True or False)         # @@True@@
    print(not True)              # @@False@@
    print(5 > 3 and 2 > 1)       # @@True@@
    print(5 > 3 and 2 > 9)       # @@False@@
    print(not (4 == 4))          # @@False@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the logical operators into the gaps to complete the beach day program.
    :show-code:

    temperature = 29
    is_raining = False
    is_weekend = True
    if temperature > 25 @@and@@ @@not@@ is_raining:
        print("Good beach weather")
    if is_weekend @@or@@ temperature > 35:
        print("No school today")

Code ordering
-------------

**Example 1:** Check two conditions with and.

.. ordering::

    age = 16
    has_licence = True
    if age >= 16 and has_licence:
        print("You can drive")

----

**Example 2:** Check if a number is outside a range.

.. ordering::

    number = 15
    if number < 1 or number > 10:
        print("Out of range")
    else:
        print("In range")

----

**Example 3:** Use not to repeat until finished.

.. ordering::

    finished = False
    count = 0
    while not finished:
        count = count + 1
        if count == 3:
            finished = True
    print(count)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``True and False`` give?

        [x] False | Correct! and needs both to be True.
        [ ] True | Incorrect. One side is False.
        [ ] None | Incorrect. Logical operators give True or False here.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        What does ``False or True`` give?

        [x] True | Correct! or needs only one side to be True.
        [ ] False | Incorrect. One side is True.
        [ ] None | Incorrect. Logical operators give True or False here.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        What does ``not (3 > 1)`` give?

        [x] False | Correct! 3 > 1 is True, and not flips it to False.
        [ ] True | Incorrect. not flips True to False.
        [ ] 3 | Incorrect. not gives True or False.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        Which condition checks that ``x`` is from 1 to 10?

        [x] ``x >= 1 and x <= 10`` | Correct! Both must be true.
        [ ] ``x >= 1 or x <= 10`` | Incorrect. Every number passes this test.
        [ ] ``x >= 1 not x <= 10`` | Incorrect. This is not valid Python.
        [ ] ``x < 1 or x > 10`` | Incorrect. This checks if x is OUTSIDE the range.


    .. multichoice::

        Why is ``if colour == "red" or "blue":`` a bug?

        [x] ``"blue"`` on its own is always True, so the if always runs | Correct! Write colour == "red" or colour == "blue".
        [ ] You cannot use or with strings | Incorrect. You can, but each side must be a full comparison.
        [ ] It should be and | Incorrect. A colour cannot be both.
        [ ] It needs brackets | Incorrect. Brackets do not fix the missing comparison.


    .. multichoice::

        Which operator is worked out first?

        [x] ``not`` | Correct! The order is not, then and, then or.
        [ ] ``and`` | Incorrect. not is done before and.
        [ ] ``or`` | Incorrect. or is done last.
        [ ] They are worked out left to right | Incorrect. not, and, or have an order.


    .. multichoice::

        ``a = True``, ``b = False``. What is ``a and not b``?

        [x] True | Correct! not b is True, and True and True is True.
        [ ] False | Incorrect. not b flips False to True.
        [ ] None | Incorrect.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        For ``A or B`` to be False...

        [x] both A and B must be False | Correct!
        [ ] only A must be False | Incorrect. If B is True, the result is True.
        [ ] only B must be False | Incorrect. If A is True, the result is True.
        [ ] one of them must be False | Incorrect. One True is enough to make or True.


    .. multichoice::

        What does ``(5 > 9 or 2 < 4) and 1 == 1`` give?

        [x] True | Correct! The bracket is True, and 1 == 1 is True.
        [ ] False | Incorrect. 2 < 4 makes the bracket True.
        [ ] 1 | Incorrect. The result is a Boolean.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        Which line means "keep looping while the game is not over"?

        [x] ``while not game_over:`` | Correct!
        [ ] ``while game_over:`` | Incorrect. This loops while the game IS over.
        [ ] ``while game_over not:`` | Incorrect. not goes before the value.
        [ ] ``while != game_over:`` | Incorrect. This is not valid Python.
