==========================
Booleans
==========================

| **Booleans** represent one of two values: ``True`` or ``False``.
| Every ``if`` statement and ``while`` loop works by turning its condition into ``True`` or ``False``.

----

Syntax Summary
==============

.. list-table::
    :widths: 30 35 35
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **Result / meaning**
    *   - ``True`` / ``False``
        - ``is_open = True``
        - The two Boolean values (capital T and F)
    *   - ``bool(value)``
        - ``bool(0)``
        - ``False``: converts a value to a Boolean
    *   - Comparison
        - ``age >= 13``
        - Gives ``True`` or ``False``
    *   - ``and`` / ``or`` / ``not``
        - ``a and not b``
        - Combine or flip Booleans
    *   - ``int(True)``
        - ``int(True)``
        - ``1`` (and ``int(False)`` is ``0``)
    *   - ``if flag:``
        - ``if is_open:``
        - Runs when ``is_open`` is ``True``

.. list-table:: Truthy and falsy values
    :widths: 50 50
    :header-rows: 1

    *   - **Falsy (count as False)**
        - **Truthy (count as True)**
    *   - ``False``, ``None``
        - ``True``
    *   - ``0``, ``0.0``
        - any other number: ``1``, ``-5``, ``0.1``
    *   - ``""`` (empty string)
        - any non-empty string: ``"a"``, ``" "``, ``"False"``
    *   - ``[]``, ``()``, ``{}``, ``set()`` (empty collections)
        - collections with something in them: ``[0]``, ``(1,)``

----

True and False as numbers
=========================

| ``True`` behaves like ``1`` and ``False`` behaves like ``0``.

.. code-block:: python

    print(int(True))
    print(1 + True)
    print(int(False))
    print(1 + False)

    # Counting how many answers were correct
    results = [True, False, True, True]
    print("Correct:", sum(results))

**Output:**

.. code-block:: text

    1
    2
    0
    1
    Correct: 3


----

Truthy and falsy values
=======================

| Almost any value counts as ``True`` if it has some sort of content.

.. code-block:: python

    # These all print False
    print(bool(False))
    print(bool(None))
    print(bool(0))
    print(bool(""))
    print(bool(()))
    print(bool([]))
    print(bool({}))

**Output:**

.. code-block:: text

    False
    False
    False
    False
    False
    False
    False


.. code-block:: python

    # These all print True
    print(bool(1))
    print(bool(" "))
    print(bool("False"))
    print(bool([2]))
    print(bool({3}))

**Output:**

.. code-block:: text

    True
    True
    True
    True
    True


Example: Checking for empty input
---------------------------------

.. code-block:: python

    for name in ["Mia", ""]:
        if name:
            print("Hello", name)
        else:
            print("You didn't type a name!")

**Output:**

.. code-block:: text

    Hello Mia
    You didn't type a name!


----

Boolean variables (flags)
=========================

| A Boolean variable that remembers whether something has happened is called a **flag**.
| Good flag names start with ``is_``, ``has_`` or ``can_``.

.. code-block:: python

    numbers = [4, 9, 15, 2]
    found_big = False

    for n in numbers:
        if n > 10:
            found_big = True

    if found_big:
        print("There is a number bigger than 10")

**Output:**

.. code-block:: text

    There is a number bigger than 10


----

Using Boolean operations
========================

| The code below uses two Booleans with nested selection.

.. code-block:: python

    is_condition1 = True
    is_condition2 = False
    if is_condition1 or is_condition2:
        if is_condition1 and is_condition2:
            my_val = 1
        elif is_condition1 and not is_condition2:
            my_val = 2
        else:
            my_val = 3
    else:
        my_val = 4
    print(my_val)

**Output:**

.. code-block:: text

    2


.. admonition:: Common mistakes
    :class: warning

    - ``true`` and ``false`` (lowercase) cause a ``NameError``. Use ``True`` and ``False``.
    - ``"True"`` in quotes is a string, not a Boolean.
    - ``if is_open == True:`` works, but ``if is_open:`` is shorter and preferred.

| Download all the worked examples on this page as one file: :download:`operators_boolean_examples.py <pythonfiles/operators_boolean_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    # Start the flag as false
    game_over = @@False@@

    # Convert 0 to a Boolean
    result = @@bool@@(0)

    # Run when logged_in is True (short form)
    if @@logged_in@@:
        print("Welcome")

.. fillin::

    # Write True or False
    print(bool(5))        # @@True@@
    print(bool(0))        # @@False@@
    print(bool(""))       # @@False@@
    print(bool(" "))      # @@True@@
    print(bool([]))       # @@False@@
    print(bool("False"))  # @@True@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the words into the gaps to complete the flag program.
    :show-code:

    scores = [45, 82, 67]
    has_failed = @@False@@
    for s in scores:
        if s < 50:
            has_failed = @@True@@
    if @@not@@ has_failed:
        print("Everyone passed")
    else:
        print("Someone needs help")

Code ordering
-------------

**Example 1:** Use a flag to remember a result.

.. ordering::

    word = "rhythm"
    has_vowel = False
    for letter in word:
        if letter in "aeiou":
            has_vowel = True
    print(has_vowel)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which of these is a Boolean value?

        [x] ``False`` | Correct!
        [ ] ``false`` | Incorrect. Booleans need a capital letter.
        [ ] ``"False"`` | Incorrect. The quotes make it a string.
        [ ] ``0.0`` | Incorrect. This is a float.


    .. multichoice::

        What does ``print(bool(""))`` display?

        [x] False | Correct! An empty string is falsy.
        [ ] True | Incorrect. The string is empty.
        [ ] "" | Incorrect. bool() gives True or False.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        What does ``print(bool("False"))`` display?

        [x] True | Correct! Any non-empty string is truthy, even "False".
        [ ] False | Incorrect. The string has text in it, so it is truthy.
        [ ] Error | Incorrect. This is valid code.
        [ ] None | Incorrect.


    .. multichoice::

        What does ``print(3 + True)`` display?

        [x] 4 | Correct! True counts as 1.
        [ ] 3True | Incorrect. True is not joined like text.
        [ ] Error | Incorrect. Python allows this.
        [ ] 3 | Incorrect. True counts as 1.


    .. multichoice::

        Which value is truthy?

        [x] ``[0]`` | Correct! The list has one item, so it is not empty.
        [ ] ``[]`` | Incorrect. An empty list is falsy.
        [ ] ``0`` | Incorrect. 0 is falsy.
        [ ] ``None`` | Incorrect. None is falsy.


    .. multichoice::

        What is a flag?

        [x] A Boolean variable that remembers if something has happened | Correct!
        [ ] A string that stores a country | Incorrect.
        [ ] A type of loop | Incorrect.
        [ ] An error message | Incorrect.


    .. multichoice::

        ``results = [True, True, False]``. What does ``sum(results)`` give?

        [x] 2 | Correct! Each True counts as 1.
        [ ] 3 | Incorrect. False counts as 0.
        [ ] True | Incorrect. sum() adds numbers.
        [ ] Error | Incorrect. Booleans can be added.


    .. multichoice::

        Which ``if`` line is the neatest way to test the Boolean ``is_ready``?

        [x] ``if is_ready:`` | Correct!
        [ ] ``if is_ready == "True":`` | Incorrect. This compares to a string and is always False.
        [ ] ``if is_ready = True:`` | Incorrect. = is assignment.
        [ ] ``if True is_ready:`` | Incorrect. Not valid Python.
