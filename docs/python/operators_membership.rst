==========================
Membership operators
==========================

| **Membership** operators check whether a value is **inside** a collection such as a string, list, tuple, set or dictionary.
| The answer is always ``True`` or ``False``.

----

Syntax Summary
==============

.. list-table::
    :widths: 15 35 30 20
    :header-rows: 1

    *   - **Operator**
        - **Gives True when...**
        - **Example**
        - **Result**
    *   - ``in``
        - the value is found in the collection
        - ``3 in [1, 2, 3]``
        - ``True``
    *   - ``not in``
        - the value is **not** found
        - ``"z" not in "cat"``
        - ``True``

.. list-table:: What ``in`` looks at
    :widths: 25 40 35
    :header-rows: 1

    *   - **Collection**
        - **in checks...**
        - **Example**
    *   - String
        - letters or groups of letters (substrings)
        - ``"ell" in "hello"`` is ``True``
    *   - List / tuple
        - whole items
        - ``"red" in ["red", "blue"]`` is ``True``
    *   - Set
        - whole items (very fast)
        - ``5 in {1, 5, 9}`` is ``True``
    *   - Dictionary
        - **keys** only
        - ``"age" in {"age": 13}`` is ``True``

----

Membership in strings
=====================

.. code-block:: python

    a = 'o'
    b = 'John'
    print(f'{a} in {b} is {a in b}')
    print(f'{a} not in {b} is {a not in b}')

    sentence = "The quick brown fox"
    print("quick" in sentence)
    print("Quick" in sentence)     # capitals matter
    print("dog" not in sentence)

**Output:**

.. code-block:: text

    o in John is True
    o not in John is False
    True
    False
    True


Example: Is it a vowel?
-----------------------

.. code-block:: python

    vowels = "aeiou"
    for letter in "python":
        if letter in vowels:
            print(letter, "is a vowel")

**Output:**

.. code-block:: text

    o is a vowel


Example: Count vowels in a word
-------------------------------

.. code-block:: python

    word = "education"
    count = 0
    for letter in word:
        if letter in "aeiou":
            count += 1
    print("Vowels:", count)

**Output:**

.. code-block:: text

    Vowels: 5


----

Membership in lists and tuples
==============================

.. code-block:: python

    x = 7
    value_list = [1, 2, 3, 4]

    print(x in value_list)
    print(x not in value_list)

    colours = ("red", "green", "blue")
    print("green" in colours)

**Output:**

.. code-block:: text

    False
    True
    True


Example: Checking a guess
-------------------------

.. code-block:: python

    secret_numbers = [3, 7, 12]
    guess = 7

    if guess in secret_numbers:
        print("You found a secret number!")
    else:
        print("Not this time.")

**Output:**

.. code-block:: text

    You found a secret number!


Example: Only add if not already there
--------------------------------------

.. code-block:: python

    names = ["Ava", "Ben"]
    for new_name in ["Ben", "Cara", "Ava", "Dev"]:
        if new_name not in names:
            names.append(new_name)
    print(names)

**Output:**

.. code-block:: text

    ['Ava', 'Ben', 'Cara', 'Dev']


----

Membership in dictionaries
==========================

| With a dictionary, ``in`` checks the **keys**, not the values.

.. code-block:: python

    stock = {"apples": 12, "pears": 0}

    print("apples" in stock)
    print(12 in stock)               # 12 is a value, not a key
    print(12 in stock.values())      # check values like this

    fruit = "bananas"
    if fruit not in stock:
        print(fruit, "is not sold here")

**Output:**

.. code-block:: text

    True
    False
    True
    bananas is not sold here


.. admonition:: Common mistakes
    :class: warning

    - ``in`` with a string looks for **text**, so ``"cat" in "concatenate"`` is ``True``.
    - ``in`` with a list looks for a **whole item**, so ``"cat" in ["concatenate"]`` is ``False``.
    - The operator is ``not in``, not ``in not``.

.. code-block:: python

    print("cat" in "concatenate")
    print("cat" in ["concatenate"])

**Output:**

.. code-block:: text

    True
    False

| Download all the worked examples on this page as one file: :download:`operators_membership_examples.py <pythonfiles/operators_membership_examples.py>`



----

Practice
========

Fill in the code
----------------

.. fillin::

    # Check if "a" is in the word
    has_a = "a" @@in@@ word

    # Check that the user is not banned
    allowed = user @@not in@@ banned_users

    # Check if the key "score" is in the dictionary
    has_score = "score" @@in@@ player

.. fillin::

    # Write True or False
    print("e" in "hello")           # @@True@@
    print("H" in "hello")           # @@False@@
    print(4 in [1, 2, 3])           # @@False@@
    print("x" not in "box")         # @@False@@
    print("age" in {"age": 13})     # @@True@@
    print(13 in {"age": 13})        # @@False@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the words into the gaps to complete the shopping list program.
    :show-code:

    shopping = ["milk", "bread"]
    item = "eggs"
    if item @@not in@@ shopping:
        shopping.append(item)
    if "milk" @@in@@ shopping:
        print("Remember the milk")
    for letter in item:
        if letter in "aeiou":
            print(letter)

Code ordering
-------------

**Example 1:** Check for a vowel.

.. ordering::

    letter = "e"
    if letter in "aeiou":
        print("Vowel")
    else:
        print("Consonant")

----

**Example 2:** Add new items only once.

.. ordering::

    pets = ["cat", "dog"]
    new_pet = "fish"
    if new_pet not in pets:
        pets.append(new_pet)
    print(pets)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``print("ap" in "apple")`` display?

        [x] True | Correct! in with a string looks for groups of letters too.
        [ ] False | Incorrect. "ap" is at the start of "apple".
        [ ] ap | Incorrect. in gives True or False.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        What does ``print(5 in [1, 2, 3])`` display?

        [x] False | Correct! 5 is not an item in the list.
        [ ] True | Incorrect. 5 is not in the list.
        [ ] 3 | Incorrect. in gives True or False.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        With a dictionary, what does ``in`` check?

        [x] The keys | Correct!
        [ ] The values | Incorrect. Use .values() to check values.
        [ ] Both keys and values | Incorrect. Only the keys.
        [ ] Nothing, it causes an error | Incorrect. in works with dictionaries.


    .. multichoice::

        Which is the correct way to write "not in"?

        [x] ``x not in items`` | Correct!
        [ ] ``x in not items`` | Incorrect.
        [ ] ``not x in not items`` | Incorrect.
        [ ] ``x !in items`` | Incorrect. !in is not Python.


    .. multichoice::

        What does ``print("P" in "python")`` display?

        [x] False | Correct! Capital P is different from lowercase p.
        [ ] True | Incorrect. Capitals matter.
        [ ] Error | Incorrect. This is valid code.
        [ ] p | Incorrect. in gives True or False.


    .. multichoice::

        What does ``print("cat" in ["concatenate", "dog"])`` display?

        [x] False | Correct! With a list, in looks for whole items only.
        [ ] True | Incorrect. "cat" is not a whole item in the list.
        [ ] Error | Incorrect. This is valid code.
        [ ] concatenate | Incorrect. in gives True or False.


    .. multichoice::

        ``scores = {"Ava": 9, "Ben": 7}``. Which line is True?

        [x] ``"Ben" in scores`` | Correct! "Ben" is a key.
        [ ] ``9 in scores`` | Incorrect. 9 is a value, not a key.
        [ ] ``"ben" in scores`` | Incorrect. Keys are case-sensitive.
        [ ] ``"Cara" in scores`` | Incorrect. "Cara" is not a key.


    .. multichoice::

        Which program counts the vowels in ``word``?

        [x] Loop over word and add 1 when ``letter in "aeiou"`` | Correct!
        [ ] Check ``word in "aeiou"`` once | Incorrect. That checks if the whole word is inside "aeiou".
        [ ] Check ``"aeiou" in word`` once | Incorrect. That looks for the text "aeiou" in the word.
        [ ] Use ``word.vowels()`` | Incorrect. Strings do not have a vowels() method.
