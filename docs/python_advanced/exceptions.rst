==========================
Managing errors
==========================

| An **exception** is an error that happens while a program is running, such as dividing by zero or typing letters when a number is expected.
| Without handling, the program crashes and shows a red error message.
| ``try`` and ``except`` let the program **catch** the error, deal with it, and keep going.

----

Syntax Summary
==============

.. code-block:: python

    try:
        # code that might cause an error
    except ValueError:
        # runs if a ValueError happens
    except ZeroDivisionError as error:
        # runs if dividing by zero; error holds the message
    else:
        # runs only if there was NO error
    finally:
        # always runs, error or not

.. list-table::
    :widths: 28 40 32
    :header-rows: 1

    *   - **Part**
        - **Example**
        - **Meaning**
    *   - ``try:``
        - ``try:`` then ``n = int(text)``
        - Code to attempt
    *   - ``except Type:``
        - ``except ValueError:``
        - Handle one kind of error
    *   - ``except (A, B):``
        - ``except (ValueError, TypeError):``
        - Handle several kinds the same way
    *   - ``except Type as e:``
        - ``print("Problem:", e)``
        - Keep the error message in ``e``
    *   - ``else:``
        - ``print("Saved!")``
        - Runs when the ``try`` worked
    *   - ``finally:``
        - ``print("Goodbye")``
        - Always runs (good for clean-up)
    *   - ``raise``
        - ``raise ValueError("Age must be positive")``
        - Cause your own error on purpose

.. list-table:: Common exceptions
    :widths: 28 42 30
    :header-rows: 1

    *   - **Exception**
        - **Cause**
        - **Example**
    *   - ``ValueError``
        - The right type but a bad value
        - ``int("hello")``
    *   - ``TypeError``
        - Mixing types that do not work together
        - ``"Age: " + 13``
    *   - ``ZeroDivisionError``
        - Dividing by zero
        - ``10 / 0``
    *   - ``IndexError``
        - A list position that does not exist
        - ``[1, 2][5]``
    *   - ``KeyError``
        - A dictionary key that does not exist
        - ``{"a": 1}["b"]``
    *   - ``NameError``
        - A variable that has not been made
        - ``print(scroe)``
    *   - ``FileNotFoundError``
        - Opening a file that is not there
        - ``open("missing.txt")``

.. admonition:: Good habits
    :class: tip

    - Catch **specific** errors (``except ValueError:``), not every error (bare ``except:``).
    - Keep the ``try`` block short: only the lines that might fail.
    - Tell the user what went wrong and what to do instead.

----

Catching invalid input
======================

| ``int()`` raises a ``ValueError`` when the text is not a whole number.

.. code-block:: python

    for text in ["42", "forty-two", "3.5"]:
        try:
            number = int(text)
            print(text, "->", number)
        except ValueError:
            print(text, "-> not a whole number")

**Output:**

.. code-block:: text

    42 -> 42
    forty-two -> not a whole number
    3.5 -> not a whole number


Keep asking until the input is valid
------------------------------------

.. code-block:: python

    while True:
        try:
            age = int(input("How old are you? "))
            break
        except ValueError:
            print("Please type a whole number, e.g. 13")
    print("Thanks, you are", age)

| The same idea with test values instead of typing:

.. code-block:: python

    typed = ["", "thirteen", "13"]
    for attempt in typed:
        try:
            age = int(attempt)
            print("Accepted:", age)
            break
        except ValueError:
            print(repr(attempt), "is not valid, try again")

**Output:**

.. code-block:: text

    '' is not valid, try again
    'thirteen' is not valid, try again
    Accepted: 13


----

Division by zero
================

.. code-block:: python

    def safe_divide(a, b):
        try:
            return a / b
        except ZeroDivisionError:
            print("Cannot divide by zero!")
            return None

    print(safe_divide(10, 4))
    print(safe_divide(10, 0))

**Output:**

.. code-block:: text

    2.5
    Cannot divide by zero!
    None


----

Several except blocks, else and finally
=======================================

.. code-block:: python

    def share_lollies(lollies_text, people_text):
        try:
            lollies = int(lollies_text)
            people = int(people_text)
            each = lollies // people
        except ValueError:
            print("  Both values must be whole numbers.")
        except ZeroDivisionError:
            print("  You need at least one person.")
        else:
            print(f"  Each person gets {each} lollies.")
        finally:
            print("  (finished checking)")

    for test in [("20", "4"), ("20", "zero"), ("20", "0")]:
        print("Input:", test)
        share_lollies(*test)

**Output:**

.. code-block:: text

    Input: ('20', '4')
      Each person gets 5 lollies.
      (finished checking)
    Input: ('20', 'zero')
      Both values must be whole numbers.
      (finished checking)
    Input: ('20', '0')
      You need at least one person.
      (finished checking)


----

Missing keys, indexes and files
===============================

.. code-block:: python

    stock = {"apples": 5}
    try:
        print(stock["pears"])
    except KeyError as error:
        print("No such item:", error)

    marks = [70, 85]
    try:
        print(marks[5])
    except IndexError:
        print("There is no mark at position 5")

    try:
        with open("does_not_exist.txt") as f:
            print(f.read())
    except FileNotFoundError:
        print("File doesn't exist, creating a new one would be the next step.")

**Output:**

.. code-block:: text

    No such item: 'pears'
    There is no mark at position 5
    File doesn't exist, creating a new one would be the next step.


----

Raising your own errors
=======================

| ``raise`` creates an error on purpose, for example when a value breaks a rule.

.. code-block:: python

    def set_age(age):
        if age < 0 or age > 120:
            raise ValueError(f"{age} is not a realistic age")
        return age

    for value in [15, -3]:
        try:
            print("Age set to", set_age(value))
        except ValueError as error:
            print("Error:", error)

**Output:**

.. code-block:: text

    Age set to 15
    Error: -3 is not a realistic age


----

Failing silently (and why to avoid it)
======================================

| ``pass`` inside ``except`` ignores the error completely. The program keeps going, but problems are hidden.

.. code-block:: python

    values = ["4", "x", "6"]
    total = 0
    for v in values:
        try:
            total += int(v)
        except ValueError:
            pass                  # silently skips "x"
    print("Total:", total)

**Output:**

.. code-block:: text

    Total: 10


| This is only sensible when skipping bad data really is what you want. Usually it is better to tell the user.

.. admonition:: Common mistakes
    :class: warning

    - A bare ``except:`` catches **everything**, even spelling mistakes in your own code, which hides bugs.
    - Putting the whole program inside one ``try`` block makes it hard to know which line failed.
    - Forgetting that code after the error line inside ``try`` does **not** run.

| Download all the worked examples on this page as one file: :download:`exceptions_examples.py <files/exceptions_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    @@try@@:
        number = int(input("Number: "))
    @@except@@ ValueError:
        print("That was not a number")
    @@else@@:
        print("Doubled:", number * 2)
    @@finally@@:
        print("Done")

.. fillin::

    # Which exception does each line cause?
    int("abc")              # @@ValueError@@
    10 / 0                  # @@ZeroDivisionError@@
    [1, 2, 3][10]           # @@IndexError@@
    {"a": 1}["z"]           # @@KeyError@@
    "Score: " + 5           # @@TypeError@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the keywords into the gaps to complete the safe average function.
    :show-code:

    def average(numbers):
        @@try@@:
            return sum(numbers) / len(numbers)
        @@except@@ @@ZeroDivisionError@@:
            return 0

    def check_mark(mark):
        if mark > 100:
            @@raise@@ ValueError("Mark too high")
        return mark

    print(average([]), check_mark(90))

Code ordering
-------------

**Example 1:** Keep asking until a whole number is typed.

.. ordering::

    while True:
        try:
            age = int(input("Age: "))
            break
        except ValueError:
            print("Please enter a number")
    print("Age is", age)

----

**Example 2:** Divide safely and report the result.

.. ordering::

    try:
        result = 100 / int(input("Divide by: "))
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print(result)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which exception does ``int("seven")`` raise?

        [x] ValueError | Correct! The type is right (a string) but the value cannot be converted.
        [ ] TypeError | Incorrect.
        [ ] NameError | Incorrect.
        [ ] SyntaxError | Incorrect.


    .. multichoice::

        When does the ``else`` block of a try statement run?

        [x] Only when no error happened in the try block | Correct!
        [ ] Always | Incorrect. That is finally.
        [ ] Only when an error happened | Incorrect. That is except.
        [ ] Never | Incorrect.


    .. multichoice::

        When does the ``finally`` block run?

        [x] Always, whether or not there was an error | Correct!
        [ ] Only when there was an error | Incorrect.
        [ ] Only when there was no error | Incorrect.
        [ ] Only if there is no else block | Incorrect.


    .. multichoice::

        What does ``raise ValueError("Too big")`` do?

        [x] Causes a ValueError on purpose with the message "Too big" | Correct!
        [ ] Prints "Too big" and carries on | Incorrect.
        [ ] Ignores the next error | Incorrect.
        [ ] Increases a value | Incorrect.


    .. multichoice::

        Why is a bare ``except:`` usually a bad idea?

        [x] It catches every error, which can hide bugs in your own code | Correct!
        [ ] It is a SyntaxError | Incorrect. It is allowed.
        [ ] It only catches ValueError | Incorrect.
        [ ] It makes the program slower | Incorrect.


    .. multichoice::

        Which exception happens when you open a file that does not exist?

        [x] FileNotFoundError | Correct!
        [ ] KeyError | Incorrect.
        [ ] IndexError | Incorrect.
        [ ] ValueError | Incorrect.


    .. multichoice::

        In ``except ValueError as e:``, what is ``e``?

        [x] The error object, which holds the message | Correct!
        [ ] The value that was typed | Incorrect.
        [ ] A Boolean | Incorrect.
        [ ] The line number | Incorrect.


    .. multichoice::

        ``try: x = 1 / 0`` then ``print("A")``, then ``except ZeroDivisionError: print("B")``. What is printed?

        [x] B | Correct! The error stops the try block before print("A").
        [ ] A | Incorrect. print("A") never runs.
        [ ] A then B | Incorrect.
        [ ] Nothing | Incorrect.
