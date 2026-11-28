==========================
Python Intro
==========================

| **Python** is a programming language: a way of writing instructions that a computer can follow.
| Python's syntax is short and readable, so programs often need fewer lines than in other languages.
| Python is used in schools, science labs, games studios, banks and by companies such as NASA, Google and Netflix.

| An **IDE** (Integrated Development Environment) is a program for writing and running code.
| Popular choices are VS Code, Thonny and IDLE. In class you may also use Grok, which runs Python in a web browser.

----

Syntax Summary
==============

.. list-table::
    :widths: 30 35 35
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **What it does**
    *   - ``print()``
        - ``print("Hello")``
        - Shows text or values on the screen
    *   - ``input()``
        - ``name = input("Name? ")``
        - Asks the user to type something (always gives a string)
    *   - Variable
        - ``age = 13``
        - Stores a value with a name
    *   - Comment
        - ``# this is a note``
        - A note for humans; Python ignores it
    *   - String
        - ``"Hello"`` or ``'Hello'``
        - Text, inside quotes
    *   - Number
        - ``42`` or ``3.14``
        - Whole numbers (``int``) and decimals (``float``)
    *   - ``int()`` / ``float()``
        - ``int("5")``
        - Converts text into a number
    *   - ``if`` / ``else``
        - ``if age >= 13:``
        - Makes a decision
    *   - ``for`` / ``while``
        - ``for i in range(3):``
        - Repeats code
    *   - Indentation
        - 4 spaces
        - Shows which lines belong inside an ``if``, loop or function

.. admonition:: Python rules to remember
    :class: tip

    - Python is **case-sensitive**: ``print`` works, ``Print`` does not.
    - Lines ending in a colon ``:`` must be followed by **indented** lines.
    - Text must be inside matching quotes: ``"Hi"`` or ``'Hi'``.
    - Python runs your code **from top to bottom**, one line at a time.

----

Your first programs
===================

Printing
--------

.. code-block:: python

    print("Hello, world!")
    print("I am learning Python.")
    print(5 + 3)
    print("5 + 3")

**Output:**

.. code-block:: text

    Hello, world!
    I am learning Python.
    8
    5 + 3


| Notice that ``5 + 3`` without quotes is worked out, but ``"5 + 3"`` in quotes is printed as text.

Variables
---------

.. code-block:: python

    name = "Sam"
    age = 13
    print(name, "is", age, "years old.")
    print("Next year", name, "will be", age + 1)

**Output:**

.. code-block:: text

    Sam is 13 years old.
    Next year Sam will be 14


Input
-----

| ``input()`` waits for the user to type something and press Enter.

.. code-block:: python

    name = input("What is your name? ")
    print("Nice to meet you,", name)

    age = int(input("How old are you? "))
    print("In 5 years you will be", age + 5)

Making a decision
-----------------

.. code-block:: python

    temperature = 31
    if temperature > 30:
        print("It's a hot day. Wear a hat!")
    else:
        print("Enjoy the weather.")

**Output:**

.. code-block:: text

    It's a hot day. Wear a hat!


Repeating
---------

.. code-block:: python

    for count in range(3):
        print("Python is fun!")

**Output:**

.. code-block:: text

    Python is fun!
    Python is fun!
    Python is fun!


----

Errors are normal
=================

| Every programmer makes errors. Reading the error message tells you what went wrong.

.. list-table::
    :widths: 25 40 35
    :header-rows: 1

    *   - **Error**
        - **Cause**
        - **Example**
    *   - ``SyntaxError``
        - The code breaks Python's grammar rules
        - ``print("Hi"`` (missing bracket)
    *   - ``NameError``
        - A name is misspelt or not created yet
        - ``Print("Hi")`` or using ``score`` before ``score = 0``
    *   - ``IndentationError``
        - Spaces at the start of a line are wrong
        - Forgetting to indent after ``if x > 5:``
    *   - ``TypeError``
        - Mixing types that do not go together
        - ``"Age: " + 13``
    *   - ``ValueError``
        - The value cannot be converted
        - ``int("hello")``

----

Python uses
===========

#. **Education**
   Python's simple syntax and readability make it an excellent language for learning programming and computer science concepts.

#. **Automation and Scripting**
   Python is often used to automate repetitive tasks, such as file management, web scraping, and testing.

#. **Software Development**
   Python is used for developing desktop applications and software prototypes. Its extensive standard library and third-party modules make it a powerful tool for software development.

#. **Game Development**
   Python can be used to create simple games. Pygame provides functionalities to develop games and multimedia applications.

#. **Data Analysis and Machine Learning**
   Python is a favourite among data scientists for data analysis, visualisation, and building machine learning models. Libraries like Pandas, NumPy, and Scikit-learn are widely used in these fields.

#. **Web Development**
   Python is used to build server-side web applications. Frameworks like Django and Flask make it easier to develop robust web applications quickly.

#. **Science and Hardware**
   Scientists use Python to analyse experiment results and draw graphs. MicroPython runs on small devices like the micro:bit and Raspberry Pi Pico to control lights, sensors and motors.

#. **Artificial Intelligence**
   Python is heavily used in AI research and development. TensorFlow and Keras are widely used for building neural networks and AI models, but other powerful libraries include PyTorch, known for its dynamic computation graph, and Hugging Face Transformers, which excels in natural language processing tasks. OpenCV is essential for computer vision applications, while XGBoost is favoured for its performance in gradient boosting.

| Download all the worked examples on this page as one file: :download:`python_intro_examples.py <pythonfiles/python_intro_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    # Show a message on the screen
    @@print@@("Good morning")

    # Ask the user for their name
    name = @@input@@("Name? ")

    # Turn the typed text into a whole number
    age = @@int@@(input("Age? "))

    # A note for humans starts with
    @@#@@ this line is ignored by Python

Code cloze
----------

.. cloze:: python
    :instructions: Drag the words into the gaps to complete the greeting program.
    :show-code:

    name = @@input@@("What is your name? ")
    age = @@int@@(input("How old are you? "))
    @@if@@ age >= 13:
        @@print@@("Hi", name, "you are a teenager")
    @@else@@:
        print("Hi", name)

Code ordering
-------------

**Example 1:** Ask for a name and greet the user.

.. ordering::

    name = input("What is your name? ")
    greeting = "Hello " + name
    print(greeting)

----

**Example 2:** Ask for a number and double it.

.. ordering::

    text = input("Enter a number: ")
    number = int(text)
    doubled = number * 2
    print(doubled)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does an IDE do?

        [x] Lets you write, run and debug code | Correct!
        [ ] Connects your computer to the internet | Incorrect.
        [ ] Stores your photos | Incorrect.
        [ ] Translates English into Python | Incorrect.


    .. multichoice::

        Which line prints Hello correctly?

        [x] ``print("Hello")`` | Correct!
        [ ] ``Print("Hello")`` | Incorrect. Python is case-sensitive.
        [ ] ``print(Hello)`` | Incorrect. Without quotes, Hello is treated as a variable name.
        [ ] ``print "Hello"`` | Incorrect. print needs brackets.


    .. multichoice::

        What does ``print("2 + 2")`` display?

        [x] 2 + 2 | Correct! Text in quotes is printed exactly.
        [ ] 4 | Incorrect. The quotes make it text.
        [ ] "2 + 2" | Incorrect. The quotes are not printed.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        What type of value does ``input()`` always give?

        [x] A string | Correct! Use int() or float() to turn it into a number.
        [ ] An integer | Incorrect.
        [ ] A float | Incorrect.
        [ ] A Boolean | Incorrect.


    .. multichoice::

        What does Python do with a line starting with ``#``?

        [x] Ignores it, because it is a comment | Correct!
        [ ] Prints it | Incorrect.
        [ ] Runs it twice | Incorrect.
        [ ] Gives an error | Incorrect.


    .. multichoice::

        ``Print("Hi")`` causes which error?

        [x] NameError | Correct! Python does not know a name called Print.
        [ ] SyntaxError | Incorrect. The grammar is fine; the name is wrong.
        [ ] ValueError | Incorrect.
        [ ] No error | Incorrect. Python is case-sensitive.


    .. multichoice::

        What must come after a line that ends with a colon ``:``?

        [x] An indented block of code | Correct!
        [ ] A comment | Incorrect.
        [ ] A blank line | Incorrect.
        [ ] Another colon | Incorrect.


    .. multichoice::

        In what order does Python run a program?

        [x] From top to bottom, one line at a time | Correct!
        [ ] From bottom to top | Incorrect.
        [ ] All lines at the same time | Incorrect.
        [ ] In alphabetical order | Incorrect.
