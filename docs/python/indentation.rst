==========================
Indentation
==========================

Python Indentation
----------------------

| Python uses **indentation** to indicate a **block of code** for selection and iteration and definition.
| Indentation refers to the spaces at the beginning of a code line.
| The number of spaces is flexible, but is usually 4 spaces for each indentation.
| A tab press can be used instead of 4 spaces, with editors converting the tab to 4 spaces.
| Errors result from not using the same number of spaces in the same block of code or for not applying indentation in blocks after a colon (:).

| Indentation is required in any block of code where the header line starts with a keyword: (**if**, **elif**, **else**, **for**, **while**, **def**, class, try, except, finally, with) and ends with a colon (:).


Code examples showing indentation:

.. image:: images/indenting.png
    :scale: 52 %
    :align: left
    :alt: indenting

.. code-block:: python

    dice = "5"
    if dice == "6":
        print("Win")
    elif dice == "1":
        print("Loose")
    else:
        print("Roll again.")

    for x in "banana":
        print(x)

    i = 10
    while i > 0:
        print(i)
        i -= 1
    print("Go.")

    def my_function():
        print("Hello from a function")




Blocks of code nested within other blocks of code need to be indented to the same level of nesting.

.. image:: images/nested_indenting.png
    :scale: 40 %
    :align: left
    :alt: nested_indenting

.. code-block:: python

    num = 3
    if num < 0:
        print("Negative number")
    else:
        if num == 0:
            print("Zero")
        else:
            print("Positive number")

    for x in "ABC":
        for y in "123":
            print(x, y)

Syntax Summary
--------------

.. list-table::
    :widths: 30 40 30
    :header-rows: 1

    *   - **Header line (ends with** ``:`` **)**
        - **Example**
        - **The indented block runs...**
    *   - ``if`` / ``elif`` / ``else``
        - ``if score > 50:``
        - only when the condition is True
    *   - ``for``
        - ``for x in range(3):``
        - once for each item
    *   - ``while``
        - ``while lives > 0:``
        - again and again while the condition is True
    *   - ``def``
        - ``def greet(name):``
        - when the function is called
    *   - ``class``
        - ``class Dog:``
        - to define the class
    *   - ``try`` / ``except``
        - ``try:``
        - to catch errors
    *   - ``with``
        - ``with open("data.txt") as f:``
        - while the file is open

.. admonition:: Indentation rules
    :class: tip

    #. Every line ending in ``:`` must be followed by at least one indented line.
    #. Use **4 spaces** for each level (pressing ``Tab`` in VS Code inserts 4 spaces).
    #. All lines in the same block must have **exactly** the same indent.
    #. A block **inside** another block is indented one more level (8 spaces, 12 spaces...).
    #. The first line **not** indented ends the block.

.. code-block:: text

    for i in range(3):            <- level 0: header
        print("Outer", i)         <- level 1: inside the for loop
        if i == 1:                <- level 1: header
            print("Middle!")      <- level 2: inside the if
    print("Done")                 <- level 0: after the loop

.. list-table:: Indentation errors
    :widths: 35 65
    :header-rows: 1

    *   - **Error**
        - **Cause**
    *   - ``IndentationError: expected an indented block``
        - Nothing indented after a line ending in ``:``
    *   - ``IndentationError: unexpected indent``
        - A line is indented when it should not be
    *   - ``IndentationError: unindent does not match any outer indentation level``
        - Lines in one block use different numbers of spaces
    *   - No error, wrong output
        - A line is in the wrong block (e.g. ``print`` inside the loop instead of after it)

----

Indenting with Conditionals
----------------------------------

**Question:**
The following sequence of code is supposed to check if a number is positive, negative, or zero, but it has indentation errors. Fix the indentation.

.. code-block:: python

    n= 10
    if n > 0:
    print("Positive")
    elif n < 0:
    print("Negative")
    else:
    print("Zero")

**Solution:**

.. code-block:: python

    n= 10
    if n > 0:
        print("Positive")
    elif n < 0:
        print("Negative")
    else:
        print("Zero")


----

Practice Questions
~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Tasks

    #. The following code is supposed to check if a number is positive, but it has indentation errors. Fix the indentation.

        ::

            n = 5
            if n > 0:
            print("Positive")

    #. The following code is supposed to check if a number is even or odd, but it has indentation errors. Fix the indentation.

        ::

            n = 4
            if n % 2 == 0:
            print("Even")
            else:
            print("Odd")

    #. The following code is supposed to check if a number is positive, negative, or zero, but it has indentation errors. Fix the indentation.

        ::

            n = 0
            if n > 0:
            print("Positive")
            elif n < 0:
            print("Negative")
            else:
            print("Zero")

    #. The following code is supposed to check if a number is positive and even, but it has indentation errors. Fix the indentation.

        ::

            n = 6
            if n > 0:
            if n % 2 == 0:
            print("Positive and even")

    #. The following code is supposed to check if a number is positive, negative, or zero, and if it is even or odd, but it has indentation errors. Fix the indentation.

        ::

            n = -3
            if n > 0:
            if n % 2 == 0:
            print("Positive and even")
            else:
            print("Positive and odd")
            elif n < 0:
            if n % 2 == 0:
            print("Negative and even")
            else:
            print("Negative and odd")
            else:
            print("Zero")


    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                The following code is supposed to check if a number is positive, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    n = 5
                    if n > 0:
                        print("Positive")

            .. tab-item:: Q2

                The following code is supposed to check if a number is even or odd, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    n = 4
                    if n % 2 == 0:
                        print("Even")
                    else:
                        print("Odd")

            .. tab-item:: Q3

                The following code is supposed to check if a number is positive, negative, or zero, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    n = 0
                    if n > 0:
                        print("Positive")
                    elif n < 0:
                        print("Negative")
                    else:
                        print("Zero")

            .. tab-item:: Q4

                The following code is supposed to check if a number is positive and even, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                        n = 6
                        if n > 0:
                            if n % 2 == 0:
                                print("Positive and even")

            .. tab-item:: Q5

                The following code is supposed to check if a number is positive, negative, or zero, and if it is even or odd, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    n = -3
                    if n > 0:
                        if n % 2 == 0:
                            print("Positive and even")
                        else:
                            print("Positive and odd")
                    elif n < 0:
                        if n % 2 == 0:
                            print("Negative and even")
                        else:
                            print("Negative and odd")
                    else:
                        print("Zero")

----

Indenting with Loops
-----------------------

**Question:**
The following code is supposed to print each character in the string "hello", but it has indentation errors. Fix the indentation.

.. code-block:: python

    for char in "hello":
    print(char)

**Solution:**

.. code-block:: python

    for char in "hello":
        print(char)

----

Practice Questions
~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Tasks

    #. The following code is supposed to print each character in the string "goodbye", but it has indentation errors. Fix the indentation.

        ::

            for char in "goodbye":
            print(char)

    #. The following code is supposed to print each item in the list ``[1, 2, 3, 4, 5]``, but it has indentation errors. Fix the indentation.

        ::

            numbers = [1, 2, 3, 4, 5]
            for num in numbers:
            print(num)

    #. The following code is supposed to print numbers from 1 to 5 using the range function, but it has indentation errors. Fix the indentation.

        ::

            for i in range(1, 6):
            print(i)

    #.  The following code is supposed to print even numbers from 1 to 10, but it has indentation errors. Fix the indentation.

        ::

            for i in range(1, 11):
            if i % 2 == 0:
            print(i)

    #. The following code is supposed to print a 3x3 grid of numbers, but it has indentation errors. Fix the indentation.

        ::

            for i in range(1, 4):
            for j in range(1, 4):
            print(i * j, end=" ")
            print()

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                The following code is supposed to print each character in the string "goodbye", but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    for char in "goodbye":
                        print(char)

            .. tab-item:: Q2

                The following code is supposed to print each item in the list ``[1, 2, 3, 4, 5]``, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    numbers = [1, 2, 3, 4, 5]
                    for num in numbers:
                        print(num)

            .. tab-item:: Q3

                The following code is supposed to print numbers from 1 to 5 using the range function, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    for i in range(1, 6):
                        print(i)

            .. tab-item:: Q4

                The following code is supposed to print even numbers from 1 to 10, but it has indentation errors. Fix the indentation

                .. code-block:: python

                    for i in range(1, 11):
                        if i % 2 == 0:
                            print(i)

            .. tab-item:: Q5

                The following code is supposed to print a 3x3 grid of numbers, but it has indentation errors. Fix the indentation.

                .. code-block:: python

                    for i in range(1, 4):
                        for j in range(1, 4):
                            print(i * j, end=" ")
                        print()

----

Indenting with Functions
----------------------------

**Question:**
The following function is supposed to print a greeting message, but it has indentation errors. Fix the indentation.

.. code-block:: python

    def greet(name):
    print(f"Hello, {name}!")

**Solution:**

.. code-block:: python

    def greet(name):
        print(f"Hello, {name}!")


----

Practice Questions
~~~~~~~~~~~~~~~~~~~~~~~~

.. admonition:: Tasks

    #. The following function, which adds two numbers, has indentation errors. Fix the indentation.

        ::

            def add_numbers(a, b):
            result = a + b
            return result

    #. The following function, which checks whether a number is even or not, has indentation errors. Fix the indentation.

        ::

            def check_even(number):
            if number % 2 == 0:
            return True
            else:
            return False

    #. The following function, which sums a list of numbers, contains indentation errors. Fix the indentation.

        ::

            def sum_list(numbers):
            total = 0
            for num in numbers:
            total += num
            return total

    #. The following function, which categorizes an age into one of three categories, has indentation errors. Fix the indentation.

        ::

            def categorize_age(age):
            if age < 13:
            category = 'Child'
            elif age < 20:
            category = 'Teenager'
            else:
            category = 'Adult'
            return category

    #. The following function, which returns the maximum number in a list, has indentation errors. Fix the indentation.

        ::

            def find_max(numbers):
            max_num = numbers[0]
            for num in numbers:
            if num > max_num:
            max_num = num
            return max_num


    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                The following function, which adds two numbers, has indentation errors. Fix the indentation.

                .. code-block:: python

                    def add_numbers(a, b):
                        result = a + b
                        return result

            .. tab-item:: Q2

                The following function, which checks whether a number is even or not, has indentation errors. Fix the indentation.

                .. code-block:: python

                    def check_even(number):
                        if number % 2 == 0:
                            return True
                        else:
                            return False

            .. tab-item:: Q3

                The following function, which sums a list of numbers, contains indentation errors. Fix the indentation.

                .. code-block:: python

                    def sum_list(numbers):
                        total = 0
                        for num in numbers:
                            total += num
                        return total

            .. tab-item:: Q4

                The following function, which categorizes an age into one of three categories, has indentation errors. Fix the indentation.

                .. code-block:: python

                    def categorize_age(age):
                        if age < 13:
                            category = 'Child'
                        elif age < 20:
                            category = 'Teenager'
                        else:
                            category = 'Adult'
                        return category


            .. tab-item:: Q5

                The following function, which returns the maximum number in a list, has indentation errors. Fix the indentation.

                .. code-block:: python

                    def find_max(numbers):
                        max_num = numbers[0]
                        for num in numbers:
                            if num > max_num:
                                max_num = num
                        return max_num

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`indentation_examples.py <pythonfiles/indentation_examples.py>`

Example 1: Inside or after the loop?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| These two programs have the same lines. Only the indentation of the last line is different.

.. code-block:: python

    total = 0
    for n in [1, 2, 3]:
        total += n
        print("Running total:", total)   # inside: runs 3 times

**Output:**

.. code-block:: text

    Running total: 1
    Running total: 3
    Running total: 6


.. code-block:: python

    total = 0
    for n in [1, 2, 3]:
        total += n
    print("Final total:", total)          # after: runs once

**Output:**

.. code-block:: text

    Final total: 6


Example 2: Nested blocks
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    for row in range(1, 4):
        print("Row", row)
        for col in range(1, 4):
            if col == row:
                print("  match at column", col)
    print("Finished")

**Output:**

.. code-block:: text

    Row 1
      match at column 1
    Row 2
      match at column 2
    Row 3
      match at column 3
    Finished


Example 3: Indentation in a function
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def check_age(age):
        if age >= 13:
            message = "teenager"
        else:
            message = "child"
        return message

    print(check_age(15))
    print(check_age(9))

**Output:**

.. code-block:: text

    teenager
    child


Example 4: A while loop with an if inside
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    count = 1
    while count <= 6:
        if count % 2 == 0:
            print(count, "is even")
        count += 1
    print("Loop over")

**Output:**

.. code-block:: text

    2 is even
    4 is even
    6 is even
    Loop over


----

Extra Practice
--------------

Fill in the spaces
~~~~~~~~~~~~~~~~~~

| Type the number of spaces at the start of each line.

.. fillin::

    for i in range(5):          # @@0@@ spaces
        if i > 2:               # @@4@@ spaces
            print(i)            # @@8@@ spaces
    print("end")                # @@0@@ spaces

.. fillin::

    # How many times is each message printed?
    for i in range(3):
        print("A")
    print("B")

    # A is printed @@3@@ times
    # B is printed @@1@@ times

Code ordering with indentation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Drag the lines into order **and** click to set the correct indentation.

**Example 1:** Print only the even numbers from 1 to 10.

.. ordering::

    for n in range(1, 11):
        if n % 2 == 0:
            print(n)
    print("Done")

----

**Example 2:** A function that grades a mark.

.. ordering::

    def grade(mark):
        if mark >= 85:
            return "A"
        elif mark >= 70:
            return "B"
        else:
            return "C"
    print(grade(77))

----

**Example 3:** Count down, then say lift off.

.. ordering::

    count = 3
    while count > 0:
        print(count)
        count -= 1
    print("Lift off!")

Multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        How many spaces are normally used for one level of indentation in Python?

        [x] 4 | Correct!
        [ ] 2 | Incorrect. Python style uses 4.
        [ ] 8 | Incorrect. 8 is two levels.
        [ ] 1 | Incorrect.


    .. multichoice::

        Which line must be followed by an indented block?

        [x] ``while x < 10:`` | Correct! Lines ending in a colon start a block.
        [ ] ``x = x + 1`` | Incorrect.
        [ ] ``print(x)`` | Incorrect.
        [ ] ``import math`` | Incorrect.


    .. multichoice::

        What error do you get with nothing indented after ``if x > 5:``?

        [x] IndentationError: expected an indented block | Correct!
        [ ] NameError | Incorrect.
        [ ] TypeError | Incorrect.
        [ ] No error | Incorrect.


    .. multichoice::

        In a loop over 5 items, an indented ``print`` runs how many times?

        [x] 5 | Correct! Indented lines are inside the loop.
        [ ] 1 | Incorrect. That is for a line after the loop.
        [ ] 0 | Incorrect.
        [ ] 6 | Incorrect.


    .. multichoice::

        A program prints the total inside the loop instead of once at the end. How do you fix it?

        [x] Remove the indentation from the print line | Correct! It then runs after the loop.
        [ ] Add more indentation to the print line | Incorrect. It would still be inside the loop.
        [ ] Add a colon to the print line | Incorrect.
        [ ] Change print to return | Incorrect.


    .. multichoice::

        An ``if`` inside a ``for`` loop. How many spaces go before the lines inside the ``if``?

        [x] 8 | Correct! Two levels of 4 spaces.
        [ ] 4 | Incorrect. That is one level.
        [ ] 0 | Incorrect.
        [ ] 12 | Incorrect. That is three levels.


    .. multichoice::

        What causes ``IndentationError: unexpected indent``?

        [x] A line is indented when it should not be | Correct!
        [ ] A missing colon | Incorrect. That is a SyntaxError.
        [ ] A misspelt variable | Incorrect. That is a NameError.
        [ ] Using Tab in VS Code | Incorrect. VS Code turns Tab into 4 spaces.
