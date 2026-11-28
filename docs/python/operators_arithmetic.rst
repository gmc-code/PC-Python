==========================
Arithmetic operators
==========================

| **Arithmetic operators** are used with numbers to do maths: adding, subtracting, multiplying, dividing and more.
| They work on integers (``int``) and decimals (``float``), and most of them behave just like a calculator.

----

Syntax Summary
==============

.. list-table::
    :widths: 12 22 18 18 30
    :header-rows: 1

    *   - **Operator**
        - **Name**
        - **Example**
        - **Result**
        - **Notes**
    *   - ``+``
        - Addition
        - ``7 + 2``
        - ``9``
        - Also joins strings: ``"ab" + "cd"`` gives ``"abcd"``
    *   - ``-``
        - Subtraction
        - ``7 - 2``
        - ``5``
        - Put ``-`` in front of a number to make it negative: ``-x``
    *   - ``*``
        - Multiplication
        - ``7 * 2``
        - ``14``
        - Also repeats strings: ``"ha" * 3`` gives ``"hahaha"``
    *   - ``/``
        - Division
        - ``7 / 2``
        - ``3.5``
        - **Always** gives a float, even ``8 / 2`` gives ``4.0``
    *   - ``//``
        - Floor division
        - ``7 // 2``
        - ``3``
        - Divides, then rounds **down** to a whole number
    *   - ``%``
        - Modulus (remainder)
        - ``7 % 2``
        - ``1``
        - The remainder left over after floor division
    *   - ``**``
        - Exponent (power)
        - ``7 ** 2``
        - ``49``
        - ``2 ** 3`` means 2 × 2 × 2

.. admonition:: Order of operations (BIDMAS)
    :class: tip

    Python follows the same order as maths class:

    #. **B**\ rackets ``( )``
    #. **I**\ ndices (powers) ``**``
    #. **D**\ ivision and **M**\ ultiplication ``/  //  %  *`` (left to right)
    #. **A**\ ddition and **S**\ ubtraction ``+  -`` (left to right)

    ``2 + 3 * 4`` is ``14``, but ``(2 + 3) * 4`` is ``20``.

----

Basic arithmetic
================

| The operators ``+``, ``-``, ``*`` and ``/`` are used in the same way as on a calculator.

.. code-block:: python

    a = 9
    b = 2

    print(a + b)
    print(a - b)
    print(a * b)
    print(a / b)
    print(a // b)
    print(a % b)
    print(a ** b)

**Output:**

.. code-block:: text

    11
    7
    18
    4.5
    4
    1
    81


| Notice that ``9 / 2`` gives ``4.5`` but ``9 // 2`` gives ``4``.

Example: Celsius to Fahrenheit
------------------------------

.. code-block:: python

    celsius_temp = 30
    fahrenheit_temp = celsius_temp * 9 / 5 + 32
    print(fahrenheit_temp)

**Output:**

.. code-block:: text

    86.0


Example: Area and perimeter of a rectangle
------------------------------------------

.. code-block:: python

    length = 12
    width = 5

    area = length * width
    perimeter = 2 * (length + width)

    print("Area:", area)
    print("Perimeter:", perimeter)

**Output:**

.. code-block:: text

    Area: 60
    Perimeter: 34


Example: Average of three test scores
-------------------------------------

| Brackets make sure the scores are added **before** dividing.

.. code-block:: python

    score1 = 72
    score2 = 85
    score3 = 90

    average = (score1 + score2 + score3) / 3
    print("Average:", average)

    # Without brackets, only score3 is divided by 3
    wrong = score1 + score2 + score3 / 3
    print("Wrong answer:", wrong)

**Output:**

.. code-block:: text

    Average: 82.33333333333333
    Wrong answer: 187.0


----

Division: ``/`` vs ``//`` vs ``%``
==================================

| ``/`` gives the exact answer as a float.
| ``//`` gives how many **whole** times one number goes into another.
| ``%`` gives what is **left over**.

| Think of sharing 17 lollies between 5 friends:

.. code-block:: python

    lollies = 17
    friends = 5

    print("Exact share:", lollies / friends)
    print("Each friend gets:", lollies // friends)
    print("Lollies left over:", lollies % friends)

**Output:**

.. code-block:: text

    Exact share: 3.4
    Each friend gets: 3
    Lollies left over: 2


Example: Odd or even
--------------------

| When dividing a whole number by 2, the remainder is ``1`` for odd numbers and ``0`` for even numbers.

.. code-block:: python

    for number in [3, 8, 15, 22]:
        if number % 2 == 0:
            print(f"{number} is even")
        else:
            print(f"{number} is odd")

**Output:**

.. code-block:: text

    3 is odd
    8 is even
    15 is odd
    22 is even


Example: Minutes to hours and minutes
-------------------------------------

.. code-block:: python

    total_minutes = 135

    hours = total_minutes // 60
    minutes = total_minutes % 60

    print(f"{total_minutes} minutes is {hours} hours and {minutes} minutes")

**Output:**

.. code-block:: text

    135 minutes is 2 hours and 15 minutes


Example: Getting the last digit of a number
-------------------------------------------

.. code-block:: python

    number = 4728
    last_digit = number % 10
    without_last = number // 10
    print(last_digit)
    print(without_last)

**Output:**

.. code-block:: text

    8
    472


----

Powers with ``**``
==================

.. code-block:: python

    print(2 ** 3)      # 2 x 2 x 2
    print(5 ** 2)      # 5 squared
    print(10 ** 6)     # one million
    print(9 ** 0.5)    # square root of 9

    side = 4
    print("Area of square:", side ** 2)
    print("Volume of cube:", side ** 3)

**Output:**

.. code-block:: text

    8
    25
    1000000
    3.0
    Area of square: 16
    Volume of cube: 64


----

Order of operations
===================

.. code-block:: python

    print(2 + 3 * 4)
    print((2 + 3) * 4)
    print(10 - 4 - 3)
    print(2 * 3 ** 2)
    print((2 * 3) ** 2)
    print(20 / 4 * 2)

**Output:**

.. code-block:: text

    14
    20
    3
    18
    36
    10.0


.. admonition:: Common mistakes
    :class: warning

    - Writing ``x`` for multiply. Python uses ``*``.
    - Writing ``^`` for powers. In Python ``^`` is something different; use ``**``.
    - Forgetting brackets when finding an average.
    - Dividing by zero: ``5 / 0`` causes a ``ZeroDivisionError``.

| Download all the worked examples on this page as one file: :download:`operators_arithmetic_examples.py <pythonfiles/operators_arithmetic_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    # Find the remainder when 23 is divided by 4
    remainder = 23 @@%@@ 4

    # Find how many whole 4s fit into 23
    whole = 23 @@//@@ 4

    # Find 3 to the power of 4
    power = 3 @@**@@ 4

    # Find the average of a and b
    average = (a + b) @@/@@ 2

.. fillin::

    # What does each line print?
    print(7 + 3)      # @@10@@
    print(7 / 2)      # @@3.5@@
    print(7 // 2)     # @@3@@
    print(7 % 2)      # @@1@@
    print(2 ** 4)     # @@16@@
    print(2 + 3 * 2)  # @@8@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the operators into the gaps to complete the program that splits a bill.
    :show-code:

    bill = 95
    people = 4
    each_exact = bill / people
    left_over = bill @@%@@ people
    tip = bill @@*@@ 0.1
    total = bill @@+@@ tip
    change = 100 @@-@@ total
    squared = people @@**@@ 2
    print(each_exact, left_over, total, change, squared)

Code ordering
-------------

**Example 1:** Calculate the area of a circle.

.. ordering::

    radius = 5
    pi = 3.14
    area = pi * radius ** 2
    print("Area:", area)

----

**Example 2:** Convert seconds into minutes and seconds.

.. ordering::

    total_seconds = 200
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    print(minutes, "min", seconds, "sec")

----

**Example 3:** Check if a number is even.

.. ordering::

    number = 14
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``print(9 / 3)`` display?

        [x] 3.0 | Correct! The / operator always gives a float.
        [ ] 3 | Incorrect. / always gives a float, so the answer is 3.0.
        [ ] 0 | Incorrect. That would be 9 % 3.
        [ ] 27 | Incorrect. That would be 9 * 3.


    .. multichoice::

        What does ``print(17 % 5)`` display?

        [x] 2 | Correct! 5 goes into 17 three times (15) with 2 left over.
        [ ] 3 | Incorrect. 3 is 17 // 5.
        [ ] 3.4 | Incorrect. 3.4 is 17 / 5.
        [ ] 85 | Incorrect. 85 is 17 * 5.


    .. multichoice::

        What does ``print(17 // 5)`` display?

        [x] 3 | Correct! // divides and rounds down to a whole number.
        [ ] 2 | Incorrect. 2 is the remainder (17 % 5).
        [ ] 3.4 | Incorrect. // removes the decimal part.
        [ ] 4 | Incorrect. // rounds down, not to the nearest.


    .. multichoice::

        Which operator is used for "to the power of" in Python?

        [x] ``**`` | Correct! 2 ** 3 is 8.
        [ ] ``^`` | Incorrect. ^ is not the power operator in Python.
        [ ] ``*`` | Incorrect. * multiplies.
        [ ] ``//`` | Incorrect. // is floor division.


    .. multichoice::

        What is the result of ``2 + 3 * 4``?

        [x] 14 | Correct! Multiplication happens first: 3 * 4 = 12, then 2 + 12 = 14.
        [ ] 20 | Incorrect. That would need brackets: (2 + 3) * 4.
        [ ] 24 | Incorrect. Check the order of operations.
        [ ] 9 | Incorrect. 3 * 4 is 12, not 7.


    .. multichoice::

        Which expression correctly finds the average of ``a``, ``b`` and ``c``?

        [x] ``(a + b + c) / 3`` | Correct! The brackets make the adding happen first.
        [ ] ``a + b + c / 3`` | Incorrect. Only c would be divided by 3.
        [ ] ``a + b + c // 3`` | Incorrect. Only c is divided, and // rounds down.
        [ ] ``(a + b + c) % 3`` | Incorrect. % gives a remainder, not an average.


    .. multichoice::

        A number ``n`` is even when...

        [x] ``n % 2 == 0`` | Correct! Even numbers have no remainder when divided by 2.
        [ ] ``n / 2 == 0`` | Incorrect. n / 2 is only 0 when n is 0.
        [ ] ``n // 2 == 1`` | Incorrect. That is only true for 2 and 3.
        [ ] ``n % 2 == 1`` | Incorrect. That tests for odd numbers.


    .. multichoice::

        What does ``print(5 ** 2)`` display?

        [x] 25 | Correct! 5 ** 2 means 5 x 5.
        [ ] 10 | Incorrect. That would be 5 * 2.
        [ ] 7 | Incorrect. That would be 5 + 2.
        [ ] 2.5 | Incorrect. That would be 5 / 2.


    .. multichoice::

        What happens when Python runs ``print(10 / 0)``?

        [x] A ZeroDivisionError occurs | Correct! You cannot divide by zero.
        [ ] It prints 0 | Incorrect. Python stops with an error.
        [ ] It prints 10 | Incorrect. Python stops with an error.
        [ ] It prints infinity | Incorrect. Python raises a ZeroDivisionError.


    .. multichoice::

        ``total_minutes = 150``. Which line gives the number of whole hours?

        [x] ``total_minutes // 60`` | Correct! 150 // 60 is 2 whole hours.
        [ ] ``total_minutes % 60`` | Incorrect. That gives the minutes left over (30).
        [ ] ``total_minutes / 60`` | Incorrect. That gives 2.5, not whole hours.
        [ ] ``total_minutes * 60`` | Incorrect. That converts to seconds.
