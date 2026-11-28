==================================
Python Numbers
==================================

| In Python, numbers are used to store numerical data and perform mathematical operations.
| The three primary built-in numeric types in Python are **integers** (whole numbers), **floats** (decimal numbers), and **complex numbers**.
| Understanding how Python handles numbers is essential for calculations, tracking scores, processing measurements, and scientific computing.

.. code-block:: python

    # Defining number variables
    age = 14          # Integer
    price = 19.99     # Float
    z = 3 + 4j        # Complex number

    print("Age:", age, type(age))
    print("Price:", price, type(price))
    print("Complex:", z, type(z))

Syntax Summary
==============

.. list-table::
    :widths: 30 32 38
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **Result**
    *   - Integer
        - ``42``, ``-7``, ``1_000_000``
        - Whole number (``int``). Underscores make big numbers easy to read.
    *   - Float
        - ``3.14``, ``2.0``, ``1.5e3``
        - Decimal (``float``). ``1.5e3`` is 1500.0
    *   - ``+ - * /``
        - ``7 / 2``
        - ``3.5`` (``/`` always gives a float)
    *   - ``//`` and ``%``
        - ``7 // 2``, ``7 % 2``
        - ``3`` and ``1`` (whole part and remainder)
    *   - ``**``
        - ``2 ** 5``
        - ``32``
    *   - ``int(x)``
        - ``int(4.9)``, ``int("12")``
        - ``4``, ``12``
    *   - ``float(x)``
        - ``float("2.5")``
        - ``2.5``
    *   - ``round(x)``
        - ``round(3.7)``
        - ``4``
    *   - ``round(x, n)``
        - ``round(3.14159, 2)``
        - ``3.14``
    *   - ``abs(x)``
        - ``abs(-8)``
        - ``8``
    *   - ``max()`` / ``min()``
        - ``max(3, 9, 4)``
        - ``9``
    *   - ``sum(list)``
        - ``sum([1, 2, 3])``
        - ``6``
    *   - ``import math``
        - ``math.sqrt(16)``
        - ``4.0``
    *   - ``math.pi``
        - ``math.pi``
        - ``3.141592653589793``
    *   - ``math.floor()`` / ``math.ceil()``
        - ``math.ceil(2.1)``
        - ``3`` (round up); ``math.floor(2.9)`` is ``2``
    *   - ``import random``
        - ``random.randint(1, 6)``
        - A random whole number from 1 to 6 (both included)
    *   - ``f"{x:.2f}"``
        - ``f"{2.5:.2f}"``
        - ``"2.50"`` (two decimal places)

.. admonition:: Floats are not always exact
    :class: note

    ``0.1 + 0.2`` gives ``0.30000000000000004`` because computers store decimals in binary.
    Use ``round()`` or an f-string like ``f"{x:.2f}"`` when showing money.

----

Numeric Types and Arithmetic Operators (+, -, *, /, //, %, **)
-------------------------------------------------------------------

Python supports various numeric data types and arithmetic operators for mathematical calculations:

- **Integers (int)**: Positive or negative whole numbers without decimals (e.g., ``42``, ``-7``).
- **Floats (float)**: Real numbers containing decimal points or scientific notation (e.g., ``3.14``, ``-0.001``).
- **Standard Operators**: Basic arithmetic includes addition (``+``), subtraction (``-``), multiplication (``*``), and division (``/``). Standard division always returns a float.
- **Specialized Operators**: Floor division (``//``) rounds down to the nearest integer, modulus (``%``) returns the division remainder, and exponentiation (``**``) raises a power.

.. code-block:: python

    # Basic arithmetic
    print(10 + 5)   # Addition -> 15
    print(10 - 5)   # Subtraction -> 5
    print(10 * 5)   # Multiplication -> 50
    print(10 / 4)   # Division -> 2.5 (Float)

    # Floor Division, Modulus, and Exponents
    print(10 // 4)  # Floor Division -> 2
    print(10 % 4)   # Modulus (Remainder) -> 2
    print(2 ** 3)   # Exponent (2 to power 3) -> 8

Quiz: Numeric Types and Arithmetic Operators
--------------------------------------------

Fill-in-the-Blanks (Cloze)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. cloze::
    :instructions: Complete the following sentences by filling in the blanks.

    1. Whole numbers without decimals belong to the @@int@@ data type in Python.
    2. Numbers containing a decimal point belong to the @@float@@ data type.
    3. Standard division using `/` always returns a @@float@@ result in Python 3.
    4. To calculate the remainder of a division, use the @@%@@ operator.
    5. To calculate powers in Python (e.g., 2 to the power of 3), use the @@**@@ operator.

Code Ordering Examples
~~~~~~~~~~~~~~~~~~~~~~

**Example 1:** Calculate floor division and remainder for 17 divided by 5.

.. ordering::

    num = 17
    quotient = num // 5
    remainder = num % 5
    print(quotient, remainder)

----

**Example 2:** Calculate total cost by multiplying item count by price.

.. ordering::

    quantity = 4
    unit_price = 2.50
    total = quantity * unit_price
    print(total)

----

**Example 3:** Raise a base number to an exponent power.

.. ordering::

    base = 3
    exponent = 4
    result = base ** exponent
    print(result)

Multiple Choice Questions
~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which data type represents whole numbers without decimal points in Python?

        [x] int | Correct! Integer (int) represents positive or negative whole numbers.
        [ ] float | Incorrect. Float represents decimal numbers.
        [ ] double | Incorrect. Python uses float for decimal numbers.
        [ ] num | Incorrect. Correct type name is int.


    .. multichoice::

        What output is produced by ``7 / 2`` in Python 3?

        [x] 3.5 | Correct! Standard division using / always yields a float result.
        [ ] 3 | Incorrect. Use floor division // to get 3.
        [ ] 3.0 | Incorrect. 7 divided by 2 gives exact float value 3.5.
        [ ] 4 | Incorrect. / returns exact division 3.5.


    .. multichoice::

        What does the modulus operator (``%``) calculate?

        [x] The remainder after division | Correct! Modulus returns leftover remainder from integer division.
        [ ] The percentage of two numbers | Incorrect. % returns division remainder.
        [ ] The result rounded down | Incorrect. Floor division // rounds down.
        [ ] Power exponentiation | Incorrect. ``**`` performs exponentiation.


    .. multichoice::

        What is the result of ``15 // 4``?

        [x] 3 | Correct! Floor division discards fractional remainder, returning 3.
        [ ] 3.75 | Incorrect. Standard division / returns 3.75; // returns 3.
        [ ] 4 | Incorrect. Discards fractional part and rounds down to 3.
        [ ] 3.0 | Incorrect. Integer floor division returns integer 3.


    .. multichoice::

        Which expression calculates $5^3$ (5 raised to the power of 3) in Python?

        [x] 5 ``**`` 3 | Correct! ``**`` is the exponentiation operator in Python.
        [ ] 5 ^ 3 | Incorrect. ^ is a bitwise XOR operator in Python.
        [ ] 5 ``*`` 3 | Incorrect. ``*`` performs multiplication.
        [ ] power(5, 3) | Incorrect. Correct exponent operator is ``**`` or pow(5, 3).


    .. multichoice::

        What type of value does ``type(4.0)`` return?

        [x] <class 'float'> | Correct! Presence of decimal point classifies 4.0 as a float.
        [ ] <class 'int'> | Incorrect. 4.0 contains a decimal point and is a float.
        [ ] <class 'double'> | Incorrect. Python decimal numbers belong to float class.
        [ ] <class 'number'> | Incorrect. Returns class 'float'.


    .. multichoice::

        What output is displayed by ``print(10 % 3)``?

        [x] 1 | Correct! 10 divided by 3 is 3 with a remainder of 1.
        [ ] 3 | Incorrect. 3 is the quotient, 1 is the remainder.
        [ ] 0 | Incorrect. 10 is not evenly divisible by 3.
        [ ] 3.33 | Incorrect. Modulus returns integer remainder 1.


    .. multichoice::

        What happens when an integer and a float are combined in an operation (e.g., ``5 + 2.0``)?

        [x] Python automatically converts the integer to a float and returns a float | Correct! Mixed numeric operations evaluate to float.
        [ ] Python raises a TypeError | Incorrect. Implicit type conversion automatically takes place.
        [ ] Returns an integer by dropping decimals | Incorrect. Evaluates to float 7.0.
        [ ] Program crashes | Incorrect. Valid arithmetic expression.


    .. multichoice::

        What is the result of ``2 + 3 * 4`` according to operator precedence?

        [x] 14 | Correct! Multiplication takes precedence over addition (3 ``*`` 4 = 12; 2 + 12 = 14).
        [ ] 20 | Incorrect. Precedence executes multiplication before addition.
        [ ] 24 | Incorrect. Follows standard operator precedence rules.
        [ ] 10 | Incorrect. Evaluates to 14.


    .. multichoice::

        Which built-in function returns the absolute value of a number (distance from zero)?

        [x] abs() | Correct! abs(-5) returns positive distance 5.
        [ ] absolute() | Incorrect. Built-in function name is abs().
        [ ] pos() | Incorrect. Function name is abs().
        [ ] convert() | Incorrect. Function name is abs().

----

Type Conversion and Rounding (int, float, round, math)
======================================================

Converting between numeric types and formatting numeric output is essential when working with calculations:

- **Converting to Integer (int)**: ``int()`` converts numeric strings or floats to integers by truncating decimal places towards zero.
- **Converting to Float (float)**: ``float()`` converts integers or valid numeric strings into floating-point numbers.
- **Rounding Numbers (round)**: ``round(number, ndigits)`` rounds a number to a specified number of decimal places.
- **The math Module**: Importing ``math`` provides access to functions like ``math.ceil()`` (round up), ``math.floor()`` (round down), and ``math.sqrt()`` (square root).

.. code-block:: python

    import math

    # Type Conversion
    val_str = "45"
    num_int = int(val_str)      # 45
    num_float = float(num_int)  # 45.0
    print(num_int, num_float)

    # Rounding
    pi_val = 3.14159
    print(round(pi_val, 2))     # Output: 3.14

    # Math Module Functions
    print(math.sqrt(16))        # Square root -> 4.0
    print(math.ceil(4.1))       # Round up -> 5
    print(math.floor(4.9))      # Round down -> 4

Quiz: Type Conversion and Rounding
----------------------------------

Fill-in-the-Blanks (Cloze)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. cloze::
    :instructions: Complete the following sentences by filling in the blanks.

    1. To convert a numeric string like `"12"` into an integer, use the @@int()@@ function.
    2. To round a floating-point number to two decimal places, use `round(val, @@2@@)`.
    3. The function used to calculate square roots in Python's math module is `math.@@sqrt()@@`.
    4. To round a decimal number UP to the nearest whole integer, use `math.@@ceil()@@`.
    5. To convert an integer like `5` into `5.0`, pass it into the @@float()@@ function.

Code Ordering Examples
~~~~~~~~~~~~~~~~~~~~~~

**Example 1:** Convert user input string into an integer and double it.

.. ordering::

    user_input = "25"
    number = int(user_input)
    result = number * 2
    print(result)

----

**Example 2:** Calculate and round square root of a number to 2 decimal places.

.. ordering::

    import math
    val = 20
    root = math.sqrt(val)
    rounded_root = round(root, 2)

----

**Example 3:** Use math.floor to round a decimal value down.

.. ordering::

    import math
    price = 12.89
    discounted_whole = math.floor(price)
    print(discounted_whole)

Multiple Choice Questions
~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``int(9.99)`` evaluate to in Python?

        [x] 9 | Correct! int() truncates decimal digits without rounding.
        [ ] 10 | Incorrect. int() truncates decimals rather than rounding up.
        [ ] 9.0 | Incorrect. int() returns an integer, not a float.
        [ ] Error | Incorrect. Valid conversion syntax.


    .. multichoice::

        What is displayed by ``print(round(3.567, 1))``?

        [x] 3.6 | Correct! Rounds 3.567 to 1 decimal place.
        [ ] 3.5 | Incorrect. 6 rounds second digit up to 3.6.
        [ ] 3.57 | Incorrect. 1 specifies 1 decimal place limit.
        [ ] 4.0 | Incorrect. Specifying 1 decimal place yields 3.6.


    .. multichoice::

        Which function from the ``math`` module always rounds a decimal number UP to the next integer?

        [x] math.ceil() | Correct! ceil() (ceiling) rounds numbers up to nearest whole integer.
        [ ] math.floor() | Incorrect. floor() rounds numbers down.
        [ ] math.up() | Incorrect. Method name is math.ceil().
        [ ] round() | Incorrect. round() follows standard nearest rounding rules.


    .. multichoice::

        What happens if you attempt ``int("12.5")`` directly?

        [x] Python raises a ValueError | Correct! int() cannot directly parse float-formatted strings; float("12.5") must be called first.
        [ ] Converts to integer 12 | Incorrect. Raises a ValueError exception.
        [ ] Converts to float 12.5 | Incorrect. int() expects integer text or floats.
        [ ] Returns 0 | Incorrect. Raises ValueError.


    .. multichoice::

        What does ``math.sqrt(25)`` return?

        [x] 5.0 | Correct! math.sqrt() returns a floating-point number 5.0.
        [ ] 5 | Incorrect. sqrt() returns float outputs.
        [ ] 25 | Incorrect. Calculates square root value.
        [ ] 625 | Incorrect. 625 is 25 squared, not square root.


    .. multichoice::

        What result is produced by ``float(7)``?

        [x] 7.0 | Correct! float() converts integer 7 into floating-point representation 7.0.
        [ ] 7 | Incorrect. Converts value to float format.
        [ ] "7.0" | Incorrect. Returns float numeric value, not string.
        [ ] 7.00 | Incorrect. Displayed as 7.0.


    .. multichoice::

        What statement imports Python's built-in mathematical library?

        [x] import math | Correct! Standard import statement for math library functions.
        [ ] include math | Incorrect. 'include' is C++ syntax.
        [ ] using math | Incorrect. 'using' is C# syntax.
        [ ] load math | Incorrect. Python uses import keyword.


    .. multichoice::

        What output is produced by ``math.floor(8.9)``?

        [x] 8 | Correct! math.floor() rounds numbers down to nearest lower integer.
        [ ] 9 | Incorrect. math.ceil() rounds up to 9.
        [ ] 8.0 | Incorrect. math.floor() returns integer 8.
        [ ] 8.9 | Incorrect. Rounds value down.


    .. multichoice::

        How does Python handle very large integers (e.g., ``10 ** 100``)?

        [x] Python handles arbitrarily large integers automatically without overflow errors | Correct! Python automatically manages memory for arbitrarily large integers.
        [ ] Causes a MemoryOverflowError | Incorrect. Python handles large integers seamlessly.
        [ ] Automatically caps values at 2,147,483,647 | Incorrect. No fixed 32-bit ceiling limit.
        [ ] Converts value to string | Incorrect. Remains integer object.


    .. multichoice::

        What does ``round(2.5)`` evaluate to in Python 3 rounding rules?

        [x] 2 | Correct! Python 3 uses 'round half to even' (banker's rounding), rounding 2.5 to nearest even integer 2.
        [ ] 3 | Incorrect. Banker's rounding rounds half values to nearest even integer (2).
        [ ] 2.5 | Incorrect. Rounds to whole integer when ndigits is omitted.
        [ ] Error | Incorrect. Valid rounding operation.

----

More Worked Examples
====================

| Download all the worked examples on this page as one file: :download:`numbers_examples.py <pythonfiles/numbers_examples.py>`

Example 1: int and float
------------------------

.. code-block:: python

    a = 10
    b = 4
    print(a / b, type(a / b))
    print(a // b, type(a // b))
    print(a + 0.0)
    print(1_000_000 + 1)

**Output:**

.. code-block:: text

    2.5 <class 'float'>
    2 <class 'int'>
    10.0
    1000001


Example 2: Rounding
-------------------

.. code-block:: python

    price = 19.987
    print(round(price))
    print(round(price, 2))
    print(f"${price:.2f}")

    print(0.1 + 0.2)
    print(round(0.1 + 0.2, 2))

**Output:**

.. code-block:: text

    20
    19.99
    $19.99
    0.30000000000000004
    0.3


Example 3: Using the math module
--------------------------------

.. code-block:: python

    import math

    radius = 3
    area = math.pi * radius ** 2
    print("Area:", round(area, 2))

    print(math.sqrt(81))
    print(math.floor(4.8))
    print(math.ceil(4.2))

**Output:**

.. code-block:: text

    Area: 28.27
    9.0
    4
    5


Example 4: How many buses?
--------------------------

| ``math.ceil()`` rounds up, which is useful when you cannot have part of something.

.. code-block:: python

    import math

    students = 130
    seats_per_bus = 48
    buses = math.ceil(students / seats_per_bus)
    print("Buses needed:", buses)

**Output:**

.. code-block:: text

    Buses needed: 3


Example 5: Statistics on a list
-------------------------------

.. code-block:: python

    temps = [22, 25, 19, 30, 27]
    print("Highest:", max(temps))
    print("Lowest:", min(temps))
    print("Total:", sum(temps))
    print("Average:", sum(temps) / len(temps))
    print("Range:", max(temps) - min(temps))

**Output:**

.. code-block:: text

    Highest: 30
    Lowest: 19
    Total: 123
    Average: 24.6
    Range: 11


Example 6: Random numbers
-------------------------

.. code-block:: python

    import random

    dice = random.randint(1, 6)
    print("You rolled", dice)

    chance = random.random()      # a float from 0.0 up to (not including) 1.0
    print(chance)

| The output changes each time you run it.

Example 7: Distance between two numbers
---------------------------------------

.. code-block:: python

    guess = 42
    secret = 50
    difference = abs(guess - secret)
    print("You were", difference, "away")

**Output:**

.. code-block:: text

    You were 8 away


.. admonition:: Common mistakes
    :class: warning

    - Forgetting ``import math`` before ``math.sqrt()`` gives a ``NameError``.
    - ``int(3.9)`` is ``3``, not ``4``. Use ``round()`` to round.
    - ``random.randint(1, 6)`` **includes** 6, but ``range(1, 6)`` does not.

----

Extra Practice
==============

Fill in the code
----------------

.. fillin::

    import math

    # Square root of 49
    root = math.@@sqrt@@(49)

    # Round 3.14159 to 2 decimal places
    short = @@round@@(3.14159, 2)

    # Always round UP
    boxes = math.@@ceil@@(items / 12)

    # Make -15 positive
    distance = @@abs@@(-15)

    # Largest value in the list
    best = @@max@@(scores)

.. fillin::

    print(7 / 2)            # @@3.5@@
    print(7 // 2)           # @@3@@
    print(int(6.99))        # @@6@@
    print(round(6.5001))    # @@7@@
    print(abs(-3))          # @@3@@
    print(min(4, 2, 8))     # @@2@@
    print(2 ** 10)          # @@1024@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the words into the gaps to complete the circle calculator.
    :show-code:

    @@import@@ math
    radius = 2.5
    area = math.@@pi@@ * radius ** 2
    circumference = 2 * math.pi * radius
    print(@@round@@(area, 1))
    print(math.@@floor@@(circumference))
    print(@@abs@@(-radius))

Code ordering
-------------

**Example 1:** Work out the average of a list of scores.

.. ordering::

    scores = [70, 85, 90]
    total = sum(scores)
    average = total / len(scores)
    print(round(average, 1))

----

**Example 2:** Roll a dice until you get a 6.

.. ordering::

    import random
    roll = 0
    while roll != 6:
        roll = random.randint(1, 6)
        print(roll)

Extra multiple choice questions
-------------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``round(2.678, 1)`` give?

        [x] 2.7 | Correct! Rounded to 1 decimal place.
        [ ] 2.6 | Incorrect. 2.678 rounds up.
        [ ] 3 | Incorrect. That would be round(2.678).
        [ ] 2.68 | Incorrect. That is 2 decimal places.


    .. multichoice::

        What does ``math.ceil(7.1)`` give?

        [x] 8 | Correct! ceil always rounds up.
        [ ] 7 | Incorrect. That is floor.
        [ ] 7.1 | Incorrect.
        [ ] 7.0 | Incorrect.


    .. multichoice::

        What does ``abs(-12)`` give?

        [x] 12 | Correct! abs gives the distance from zero.
        [ ] -12 | Incorrect.
        [ ] 0 | Incorrect.
        [ ] Error | Incorrect.


    .. multichoice::

        Which line could print 6?

        [x] ``print(random.randint(1, 6))`` | Correct! randint includes both ends.
        [ ] ``print(random.randint(1, 5))`` | Incorrect. The largest is 5.
        [ ] ``print(list(range(1, 6))[5])`` | Incorrect. That list has only 5 items, so this is an IndexError.
        [ ] ``print(random.random())`` | Incorrect. random() gives a float below 1.


    .. multichoice::

        What type is the result of ``8 / 4``?

        [x] float | Correct! / always gives a float (2.0).
        [ ] int | Incorrect.
        [ ] str | Incorrect.
        [ ] bool | Incorrect.


    .. multichoice::

        What must you write before using ``math.sqrt()``?

        [x] ``import math`` | Correct!
        [ ] ``include math`` | Incorrect. Python uses import.
        [ ] ``using math`` | Incorrect.
        [ ] Nothing | Incorrect. You get a NameError without import.


    .. multichoice::

        What does ``sum([2, 4, 6]) / 3`` give?

        [x] 4.0 | Correct! 12 / 3 is 4.0.
        [ ] 4 | Incorrect. / gives a float.
        [ ] 12 | Incorrect. That is just the sum.
        [ ] 2 | Incorrect.


    .. multichoice::

        Which shows ``x = 5.5`` as ``5.50``?

        [x] ``f"{x:.2f}"`` | Correct!
        [ ] ``round(x, 2)`` | Incorrect. This gives 5.5 because trailing zeros are dropped.
        [ ] ``int(x)`` | Incorrect. This gives 5.
        [ ] ``str(x) + 2`` | Incorrect. This is a TypeError.
