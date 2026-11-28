==========================
Comparison operators
==========================

| **Comparison** operators compare two values.
| The answer to a comparison is always a Boolean: ``True`` or ``False``.
| Comparisons are used in ``if`` statements and ``while`` loops to make decisions.

| Here are some comparisons written in English::

    score is greater than 100
    name equals "Harry"
    acceleration is not equal to 0

| The same comparisons written in Python:

.. code-block:: python

    score > 100
    name == "Harry"
    acceleration != 0

----

Syntax Summary
==============

.. list-table::
    :widths: 15 30 25 30
    :header-rows: 1

    *   - **Operator**
        - **Meaning**
        - **Example**
        - **Result**
    *   - ``==``
        - Equal to
        - ``5 == 5``
        - ``True``
    *   - ``!=``
        - Not equal to
        - ``5 != 3``
        - ``True``
    *   - ``>``
        - Greater than
        - ``5 > 8``
        - ``False``
    *   - ``<``
        - Less than
        - ``5 < 8``
        - ``True``
    *   - ``>=``
        - Greater than or equal to
        - ``5 >= 5``
        - ``True``
    *   - ``<=``
        - Less than or equal to
        - ``9 <= 5``
        - ``False``
    *   - ``a < x < b``
        - Chained: x is between a and b
        - ``1 < 3 < 5``
        - ``True``

.. admonition:: ``=`` is not ``==``
    :class: warning

    - ``=`` **stores** a value in a variable: ``age = 13``
    - ``==`` **asks a question**: "are these equal?" ``age == 13``

    Writing ``if age = 13:`` is a ``SyntaxError``.

----

Comparing numbers
=================

.. code-block:: python

    a = 7
    b = 3
    print(f'{a} == {b} is {a == b}')
    print(f'{a} != {b} is {a != b}')
    print(f'{a} > {b} is {a > b}')
    print(f'{a} < {b} is {a < b}')
    print(f'{a} >= {b} is {a >= b}')
    print(f'{a} <= {b} is {a <= b}')

**Output:**

.. code-block:: text

    7 == 3 is False
    7 != 3 is True
    7 > 3 is True
    7 < 3 is False
    7 >= 3 is True
    7 <= 3 is False


Example: Pass or fail
---------------------

.. code-block:: python

    score = 48
    pass_mark = 50

    passed = score >= pass_mark
    print("Passed:", passed)

    if score >= pass_mark:
        print("Well done!")
    else:
        print("You needed", pass_mark - score, "more marks.")

**Output:**

.. code-block:: text

    Passed: False
    You needed 2 more marks.


Example: Integers and floats can be compared
--------------------------------------------

.. code-block:: python

    print(5 == 5.0)
    print(0.5 < 1)
    print(10 / 2 == 5)

**Output:**

.. code-block:: text

    True
    True
    True


----

Chained comparisons
===================

| Python lets you check if a value is **between** two others in one step, just like in maths.

.. code-block:: python

    temperature = 23

    print(18 <= temperature <= 25)   # comfortable range?
    print(0 < temperature < 10)

    age = 14
    if 12 <= age <= 15:
        print("Junior school student")

**Output:**

.. code-block:: text

    True
    False
    Junior school student


----

Comparing strings
=================

| Strings can be compared too.
| ``==`` checks if the text is **exactly** the same, including capital letters and spaces.

.. code-block:: python

    password = "Python123"

    print(password == "Python123")
    print(password == "python123")    # capital P matters
    print("cat" != "dog")

**Output:**

.. code-block:: text

    True
    False
    True


| Use ``.lower()`` to compare text without worrying about capitals:

.. code-block:: python

    answer = "YES"
    print(answer == "yes")
    print(answer.lower() == "yes")

**Output:**

.. code-block:: text

    False
    True


| ``<`` and ``>`` compare strings in dictionary (alphabetical) order.
| Capital letters come before lowercase letters.

.. code-block:: python

    print("apple" < "banana")
    print("Zebra" < "apple")
    print("cat" < "catch")

**Output:**

.. code-block:: text

    True
    True
    True


.. admonition:: Common mistakes
    :class: warning

    - Comparing a string to a number: ``"5" == 5`` is ``False``.
      Convert first: ``int("5") == 5`` is ``True``.
    - Using ``=>`` or ``=<``. The correct operators are ``>=`` and ``<=``.
    - Forgetting that ``"Yes"`` and ``"yes"`` are different strings.

.. code-block:: python

    user_input = "5"     # input() always gives a string
    print(user_input == 5)
    print(int(user_input) == 5)

**Output:**

.. code-block:: text

    False
    True

| Download all the worked examples on this page as one file: :download:`operators_comparison_examples.py <pythonfiles/operators_comparison_examples.py>`



----

Practice
========

Fill in the code
----------------

.. fillin::

    # Check if score is greater than or equal to 50
    passed = score @@>=@@ 50

    # Check if name is exactly "Ava"
    is_ava = name @@==@@ "Ava"

    # Check if speed is not zero
    moving = speed @@!=@@ 0

    # Check if height is less than 120
    too_short = height @@<@@ 120

.. fillin::

    # Write True or False for each line
    print(10 > 3)         # @@True@@
    print(4 == 4.0)       # @@True@@
    print(7 <= 6)         # @@False@@
    print("A" == "a")     # @@False@@
    print(3 != 3)         # @@False@@
    print(1 < 5 < 10)     # @@True@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the comparison operators into the gaps to complete the ticket price program.
    :show-code:

    age = 15
    if age @@<@@ 5:
        price = 0
    elif age @@<=@@ 17:
        price = 10
    elif age @@>=@@ 65:
        price = 8
    else:
        price = 20
    if price @@==@@ 0:
        print("Free entry")
    if price @@!=@@ 0:
        print("Price:", price)

Code ordering
-------------

**Example 1:** Check if a student passed.

.. ordering::

    score = 67
    if score >= 50:
        print("Pass")
    else:
        print("Fail")

----

**Example 2:** Check a password, ignoring capitals.

.. ordering::

    attempt = "SECRET"
    correct = "secret"
    if attempt.lower() == correct:
        print("Access granted")

----

**Example 3:** Check if a temperature is comfortable.

.. ordering::

    temperature = 21
    is_comfortable = 18 <= temperature <= 25
    print(is_comfortable)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which operator checks if two values are equal?

        [x] ``==`` | Correct! == compares two values.
        [ ] ``=`` | Incorrect. = assigns a value to a variable.
        [ ] ``===`` | Incorrect. === is not a Python operator.
        [ ] ``!=`` | Incorrect. != checks if values are NOT equal.


    .. multichoice::

        What does ``print(8 >= 8)`` display?

        [x] True | Correct! 8 is equal to 8, so "greater than or equal to" is True.
        [ ] False | Incorrect. >= includes equal values.
        [ ] 8 | Incorrect. Comparisons give True or False.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        What does ``print("Cat" == "cat")`` display?

        [x] False | Correct! Capital letters make the strings different.
        [ ] True | Incorrect. Python is case-sensitive when comparing strings.
        [ ] Error | Incorrect. This is valid code.
        [ ] cat | Incorrect. Comparisons give True or False.


    .. multichoice::

        What does ``print("5" == 5)`` display?

        [x] False | Correct! A string is never equal to an integer.
        [ ] True | Incorrect. "5" is text and 5 is a number.
        [ ] Error | Incorrect. == can compare different types; it just gives False.
        [ ] 5 | Incorrect. Comparisons give True or False.


    .. multichoice::

        Which code checks that ``x`` is between 1 and 10, including 1 and 10?

        [x] ``1 <= x <= 10`` | Correct! A chained comparison including both ends.
        [ ] ``1 < x < 10`` | Incorrect. This leaves out 1 and 10.
        [ ] ``1 => x =< 10`` | Incorrect. => and =< are not valid operators.
        [ ] ``x == 1 to 10`` | Incorrect. This is not valid Python.


    .. multichoice::

        What type of value does a comparison always produce?

        [x] A Boolean (True or False) | Correct!
        [ ] An integer | Incorrect. Comparisons give True or False.
        [ ] A string | Incorrect. Comparisons give True or False.
        [ ] A float | Incorrect. Comparisons give True or False.


    .. multichoice::

        What does ``print(3 != 4)`` display?

        [x] True | Correct! 3 is not equal to 4.
        [ ] False | Incorrect. != asks "are they different?", and they are.
        [ ] 1 | Incorrect. Comparisons give True or False.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        Why does ``if age = 12:`` cause an error?

        [x] A single = assigns; a comparison needs == | Correct!
        [ ] 12 must be in quotes | Incorrect. The problem is the single =.
        [ ] if statements cannot use numbers | Incorrect. The problem is the single =.
        [ ] The colon is in the wrong place | Incorrect. The problem is the single =.


    .. multichoice::

        What does ``print("apple" < "banana")`` display?

        [x] True | Correct! "a" comes before "b" in alphabetical order.
        [ ] False | Incorrect. Strings compare in alphabetical order.
        [ ] Error | Incorrect. Strings can be compared with <.
        [ ] apple | Incorrect. Comparisons give True or False.


    .. multichoice::

        ``answer = input("Continue? ")`` and the user types ``YES``. Which test is True?

        [x] ``answer.lower() == "yes"`` | Correct! .lower() turns YES into yes.
        [ ] ``answer == "yes"`` | Incorrect. "YES" and "yes" are different.
        [ ] ``answer = "yes"`` | Incorrect. That is assignment, not comparison.
        [ ] ``answer == yes`` | Incorrect. yes without quotes is a variable name.
