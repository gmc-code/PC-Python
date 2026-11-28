==================================
Python Strings
==================================

| In Python, a **string** is a sequence of characters used to store and manipulate text.
| Text values are enclosed inside single quotes (``'...'``) or double quotes (``"..."``).
| Strings are fundamental in Python programs for handling user input, displaying output messages, and processing text data.

.. code-block:: python

    # Defining string variables
    greeting = "Hello, World!"
    name = 'Alex'

    print(greeting)
    print("Welcome,", name)

    # Checking data type
    print(type(greeting))  # Output: <class 'str'>

Syntax Summary
==============

``word = "python"`` is used in the examples below.

.. list-table::
    :widths: 30 30 40
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **Result / meaning**
    *   - ``"text"`` or ``'text'``
        - ``"Hi"``
        - A string (text). Use matching quotes.
    *   - ``"""..."""``
        - ``"""Dear Sam,`` (new lines) ``Bye"""``
        - A string over several lines
    *   - ``+``
        - ``"py" + "thon"``
        - ``"python"`` (join)
    *   - ``*``
        - ``"ha" * 3``
        - ``"hahaha"`` (repeat)
    *   - ``len(s)``
        - ``len(word)``
        - ``6`` (number of characters)
    *   - ``s[i]``
        - ``word[0]``, ``word[-1]``
        - ``"p"``, ``"n"`` (first and last character)
    *   - ``s[start:stop]``
        - ``word[0:3]``
        - ``"pyt"`` (stop is **not** included)
    *   - ``s[:n]`` / ``s[n:]``
        - ``word[:2]``, ``word[2:]``
        - ``"py"``, ``"thon"``
    *   - ``s[::-1]``
        - ``word[::-1]``
        - ``"nohtyp"`` (reversed)
    *   - ``in``
        - ``"th" in word``
        - ``True``
    *   - ``s.upper()`` / ``s.lower()``
        - ``word.upper()``
        - ``"PYTHON"``
    *   - ``s.title()`` / ``s.capitalize()``
        - ``"hello world".title()``
        - ``"Hello World"``
    *   - ``s.strip()``
        - ``"  hi  ".strip()``
        - ``"hi"`` (removes spaces from both ends)
    *   - ``s.replace(old, new)``
        - ``word.replace("p", "j")``
        - ``"jython"``
    *   - ``s.count(x)``
        - ``"banana".count("a")``
        - ``3``
    *   - ``s.find(x)``
        - ``word.find("h")``
        - ``3`` (position, or ``-1`` if not found)
    *   - ``s.split()``
        - ``"a b c".split()``
        - ``["a", "b", "c"]``
    *   - ``sep.join(list)``
        - ``"-".join(["a", "b"])``
        - ``"a-b"``
    *   - ``s.startswith(x)``
        - ``word.startswith("py")``
        - ``True``
    *   - ``s.isdigit()``
        - ``"123".isdigit()``
        - ``True``
    *   - ``str(x)``
        - ``str(42)``
        - ``"42"``
    *   - ``f"...{x}..."``
        - ``f"Age: {age}"``
        - Puts variable values into text

.. admonition:: Index positions
    :class: tip

    For ``word = "python"``:

    .. code-block:: text

          p   y   t   h   o   n
          0   1   2   3   4   5     <- positive index
         -6  -5  -4  -3  -2  -1     <- negative index

    Strings are **immutable**: ``word[0] = "j"`` gives a ``TypeError``. Make a new string instead.

----

Basic String Operations and Indexing (concatenation, len, indexing, slicing)
=============================================================================

Python provides built-in tools and syntax for measuring, combining, and extracting parts of strings:

- **String Length (len)**: The ``len()`` function returns the total count of characters in a string, including spaces and punctuation.
- **Concatenation (+)**: The ``+`` operator joins two or more strings together into a single string.
- **String Indexing ([ ])**: Individual characters are accessed using zero-based index numbers in square brackets (e.g., ``text[0]`` gets the first character).
- **String Slicing ([start:stop])**: Extracts a substring from the ``start`` index up to, but **not including**, the ``stop`` index.
- **Negative Indexing**: Using negative numbers accesses characters counting from the right end of the string (e.g., ``text[-1]`` gets the last character).

.. code-block:: python

    message = "Python"

    # Measuring length
    print(len(message))  # Output: 6

    # Indexing
    print(message[0])   # Output: 'P' (first character)
    print(message[-1])  # Output: 'n' (last character)

    # Slicing
    print(message[0:2]) # Output: 'Py'
    print(message[2:])  # Output: 'thon'

    # Concatenation
    full_text = message + " Programming"
    print(full_text)    # Output: 'Python Programming'

Quiz: Basic String Operations and Indexing
------------------------------------------

Fill-in-the-Blanks (Cloze)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. cloze::
    :instructions: Complete the following sentences by filling in the blanks.

    1. Python string indices start at @@0@@ for the first character.
    2. To get the total number of characters in a string, use the @@len()@@ function.
    3. Combining two strings together using the `+` operator is called @@concatenation@@.
    4. To access the last character of a string using negative indexing, use index @@-1@@.
    5. In string slicing `text[1:4]`, character at index position @@4@@ is excluded.

Code Ordering Examples
~~~~~~~~~~~~~~~~~~~~~~

**Example 1:** Concatenate a first name and last name with a space in between.

.. ordering::

    first_name = "Sarah"
    last_name = "Connor"
    full_name = first_name + " " + last_name
    print(full_name)

----

**Example 2:** Extract the first three characters of a string using slicing.

.. ordering::

    word = "Computer"
    prefix = word[0:3]
    print(prefix)

----

**Example 3:** Find and print the last character of a user-entered word.

.. ordering::

    user_word = "Python"
    last_char = user_word[-1]
    print(last_char)

Multiple Choice Questions
~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What index position represents the first character in a Python string?

        [x] 0 | Correct! Python uses zero-based indexing, so the first character is at index 0.
        [ ] 1 | Incorrect. Indexing begins at 0, not 1.
        [ ] -1 | Incorrect. -1 represents the last character from the right.
        [ ] First | Incorrect. Integer indices are used.


    .. multichoice::

        What is the result of ``len("Hello World")``?

        [x] 11 | Correct! len counts all 10 letters plus the 1 space character (total 11).
        [ ] 10 | Incorrect. The space character between words is included in length.
        [ ] 12 | Incorrect. Count total letters plus space.
        [ ] 2 | Incorrect. Returns total character count, not word count.


    .. multichoice::

        Given ``text = "Coding"``, what does ``text[1:4]`` evaluate to?

        [x] "odi" | Correct! Includes index 1 ('o'), 2 ('d'), and 3 ('i'), excluding index 4.
        [ ] "Codi" | Incorrect. Index 0 ('C') is excluded because slicing starts at index 1.
        [ ] "odin" | Incorrect. Index 4 ('n') is excluded from the slice result.
        [ ] "od" | Incorrect. Includes indices 1, 2, and 3.


    .. multichoice::

        What operator is used to concatenate strings in Python?

        [x] "+" | Correct! The + operator joins strings end-to-end.
        [ ] ``"*"`` | Incorrect. The ``*`` operator repeats strings.
        [ ] "&"| Incorrect. & is a bitwise operator.
        [ ] "." | Incorrect. Dot operator is used for methods/attributes.


    .. multichoice::

        What character is returned by ``"Python"[-1]``?

        [x] "n" | Correct! Negative index -1 references the last character.
        [ ] "P" | Incorrect. "P" is at index 0.
        [ ] "o" | Incorrect. "o" is at index -2.
        [ ] Error | Incorrect. Negative indices are valid.


    .. multichoice::

        What happens when you execute ``"Py" * 3``?

        [x] "PyPyPy" | Correct! Multiplying a string by an integer repeats it that many times.
        [ ] "Py3" | Incorrect. ``*`` repeats the text sequence.
        [ ] TypeError | Incorrect. String repetition with integers is valid.
        [ ] "Py Py Py" | Incorrect. No extra spaces are inserted automatically.


    .. multichoice::

        Which expression gets characters from index 3 up to the very end of ``word = "Elephant"``?

        [x] word[3:] | Correct! Omitting the stop index slices through to the end of the string.
        [ ] word[:3] | Incorrect. Slices from start up to index 3.
        [ ] word[3] | Incorrect. Retrieves single character at index 3.
        [ ] word[3:-1] | Incorrect. Excludes the final character.


    .. multichoice::

        Are Python strings mutable (can you change a character directly like ``text[0] = 'A'``)?

        [x] No, strings are immutable and cannot be modified in-place | Correct! Attempting to reassign individual characters raises a TypeError.
        [ ] Yes, characters can be changed directly | Incorrect. Strings are immutable data structures.
        [ ] Yes, but only if using double quotes | Incorrect. Quote style does not alter immutability.
        [ ] No, unless wrapped in a list | Incorrect. Strings themselves remain immutable.


    .. multichoice::

        What output is produced by ``"Cat" + "Dog"``?

        [x] "CatDog" | Correct! Concatenates both strings without adding spaces.
        [ ] "Cat Dog" | Incorrect. No space is added unless explicitly included in string literals.
        [ ] "Cat+Dog" | Incorrect. Combines string contents directly.
        [ ] TypeError | Incorrect. Joining two strings with + is valid.


    .. multichoice::

        What does ``"Code"[:]`` return?

        [x] "Code" | Correct! Omitting both start and stop slices creates a full copy of the string.
        [ ] "" | Incorrect. Returns entire original text content.
        [ ] "C" | Incorrect. Full text slice is returned.
        [ ] Error | Incorrect. Valid slice syntax.

----

String Methods and Formatting (upper, lower, strip, replace, f-strings)
========================================================================

Python includes powerful built-in methods to transform text and format dynamic variables:

- **Case Conversion**: Methods ``.upper()`` and ``.lower()`` convert text entirely to uppercase or lowercase.
- **Trimming Whitespace**: The ``.strip()`` method removes leading and trailing spaces from a string.
- **Replacing Substrings**: The ``.replace(old, new)`` method substitutes occurrences of a substring with new text.
- **Formatted String Literals (f-strings)**: Prefixing a string with ``f"..."`` allows inserting variables directly inside curly braces ``{variable}``.

.. code-block:: python

    raw_text = "   python programming   "

    # Cleaning and case transformation
    clean_text = raw_text.strip().upper()
    print(clean_text)  # Output: 'PYTHON PROGRAMMING'

    # Replacing text
    sentence = "I like apples"
    new_sentence = sentence.replace("apples", "oranges")
    print(new_sentence)  # Output: 'I like oranges'

    # f-string formatting
    name = "Jordan"
    score = 95
    print(f"Student {name} scored {score} points.")

Quiz: String Methods and Formatting
-----------------------------------

Fill-in-the-Blanks (Cloze)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. cloze::
    :instructions: Complete the following sentences by filling in the blanks.

    1. To convert all characters in a string to lowercase, use the @@.lower()@@ method.
    2. To remove extra spaces from both ends of a string, use the @@.strip()@@ method.
    3. To substitute parts of a string with new text, use the @@.replace()@@ method.
    4. Formatted string literals begin with the letter @@f@@ placed before the opening quote.
    5. Inside an f-string, variable names are placed inside @@curly braces@@ `{}`.

Code Ordering Examples
~~~~~~~~~~~~~~~~~~~~~~

**Example 1:** Clean user input by removing spaces and converting to lowercase.

.. ordering::

    user_input = "  YES  "
    cleaned = user_input.strip()
    result = cleaned.lower()

----

**Example 2:** Construct an f-string combining text and numeric variables.

.. ordering::

    item = "Book"
    price = 12
    msg = f"The {item} costs ${price}."

----

**Example 3:** Replace spaces in a phrase with hyphens.

.. ordering::

    title = "python lesson plan"
    slug = title.replace(" ", "-")
    print(slug)

Multiple Choice Questions
~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which string method converts every letter in a string to uppercase?

        [x] .upper() | Correct! .upper() returns a copy of the string in all capital letters.
        [ ] .to_upper() | Incorrect. Method name is .upper().
        [ ] .capitalize() | Incorrect. .capitalize() only capitalizes the first character.
        [ ] .uppercase() | Incorrect. Method name is .upper().


    .. multichoice::

        What is the effect of ``"  hello  ".strip()``?

        [x] "hello" | Correct! Removes spaces from both leading and trailing edges.
        [ ] "hello  " | Incorrect. Removes whitespace from both ends.
        [ ] "  hello" | Incorrect. Removes whitespace from both ends.
        [ ] "h e l l o" | Incorrect. Only affects leading and trailing spaces.


    .. multichoice::

        Which string method is used to swap specific characters or words with new ones?

        [x] .replace() | Correct! .replace(old, new) substitutes matching substrings.
        [ ] .swap() | Incorrect. Correct method name is .replace().
        [ ] .change() | Incorrect. Correct method name is .replace().
        [ ] .substitute() | Incorrect. Correct method name is .replace().


    .. multichoice::

        What prefix letter identifies a formatted string literal in Python?

        [x] f | Correct! Placing 'f' before opening quotes turns a string into an f-string.
        [ ] s | Incorrect. Prefix 'f' is required.
        [ ] v | Incorrect. Prefix 'f' is required.
        [ ] str | Incorrect. Use lowercase 'f' prefix.


    .. multichoice::

        Given ``age = 14``, which syntax correctly formats the string using an f-string?

        [x] f"I am {age} years old" | Correct! Uses f prefix and curly braces around variables.
        [ ] "I am {age} years old" | Incorrect. Missing leading 'f' prefix.
        [ ] f"I am $age years old" | Incorrect. Variables must be enclosed in curly braces {}.
        [ ] str("I am" + age + "years old") | Incorrect. Raises TypeError combining string and int.


    .. multichoice::

        What does ``"python".capitalize()`` do?

        [x] Capitalizes the first letter, returning "Python" | Correct! .capitalize() capitalizes initial letter only.
        [ ] Capitalizes all letters, returning "PYTHON" | Incorrect. All caps requires .upper().
        [ ] Returns True if capitalized | Incorrect. Returns transformed string copy.
        [ ] Reverses character order | Incorrect. Capitalizes first character.


    .. multichoice::

        What is displayed by ``print("abc".upper())``?

        [x] "ABC" | Correct! Converts all lowercase characters to uppercase.
        [ ] "abc" | Incorrect. Transformed string is printed.
        [ ] "Abc" | Incorrect. .upper() converts all characters to uppercase.
        [ ] None | Incorrect. Method returns transformed string value.


    .. multichoice::

        Which method checks if a string contains only numeric digits?

        [x] .isdigit() | Correct! Returns True if all characters in string are digits.
        [ ] .isnumber() | Incorrect. Method name is .isdigit() or .isnumeric().
        [ ] .check_int() | Incorrect. Method name is .isdigit().
        [ ] .has_digits() | Incorrect. Method name is .isdigit().


    .. multichoice::

        How do string methods like ``.lower()`` affect the original variable content?

        [x] They return a new modified string without changing the original variable | Correct! Strings are immutable, so methods return new string objects.
        [ ] They permanently overwrite original variable data | Incorrect. Original variable remains unchanged unless reassigned.
        [ ] They cause a SyntaxError | Incorrect. Method execution is valid.
        [ ] They delete original variable | Incorrect. Returns new modified value.


    .. multichoice::

        What string method splits a single string into a list of words using space separators?

        [x] .split() | Correct! .split() divides strings by delimiters into list items.
        [ ] .divide() | Incorrect. Method name is .split().
        [ ] .cut() | Incorrect. Method name is .split().
        [ ] .separate() | Incorrect. Method name is .split().

----

More Worked Examples
====================

| Download all the worked examples on this page as one file: :download:`strings_examples.py <pythonfiles/strings_examples.py>`

Example 1: Indexing and slicing
-------------------------------

.. code-block:: python

    word = "python"

    print(word[0])
    print(word[-1])
    print(word[1:4])
    print(word[:3])
    print(word[3:])
    print(word[::-1])
    print(len(word))

**Output:**

.. code-block:: text

    p
    n
    yth
    pyt
    hon
    nohtyp
    6


Example 2: Making initials
--------------------------

.. code-block:: python

    first_name = "Mia"
    last_name = "Nguyen"

    initials = first_name[0] + last_name[0]
    print(initials)
    print(first_name + " " + last_name)

**Output:**

.. code-block:: text

    MN
    Mia Nguyen


Example 3: Cleaning up user input
---------------------------------

| ``.strip()`` removes extra spaces and ``.lower()`` makes the answer easy to compare.

.. code-block:: python

    answer = "  YES  "
    clean = answer.strip().lower()
    print("[" + clean + "]")

    if clean == "yes":
        print("You said yes!")

**Output:**

.. code-block:: text

    [yes]
    You said yes!


Example 4: Counting and finding
-------------------------------

.. code-block:: python

    sentence = "the cat sat on the mat"

    print(sentence.count("at"))
    print(sentence.find("sat"))
    print(sentence.find("dog"))
    print(sentence.replace("cat", "dog"))
    print(sentence.upper())

**Output:**

.. code-block:: text

    3
    8
    -1
    the dog sat on the mat
    THE CAT SAT ON THE MAT


Example 5: Splitting and joining
--------------------------------

.. code-block:: python

    sentence = "Python is really fun"
    words = sentence.split()
    print(words)
    print("Number of words:", len(words))

    joined = "-".join(words)
    print(joined)

**Output:**

.. code-block:: text

    ['Python', 'is', 'really', 'fun']
    Number of words: 4
    Python-is-really-fun


Example 6: Looping over a string
--------------------------------

.. code-block:: python

    word = "banana"
    for letter in word:
        print(letter, end=" ")
    print()

    vowels = 0
    for letter in word:
        if letter in "aeiou":
            vowels += 1
    print("Vowels:", vowels)

**Output:**

.. code-block:: text

    b a n a n a 
    Vowels: 3


Example 7: Checking for a palindrome
------------------------------------

| A palindrome reads the same forwards and backwards.

.. code-block:: python

    for word in ["racecar", "level", "python"]:
        if word == word[::-1]:
            print(word, "is a palindrome")
        else:
            print(word, "is not a palindrome")

**Output:**

.. code-block:: text

    racecar is a palindrome
    level is a palindrome
    python is not a palindrome


Example 8: Joining text and numbers
-----------------------------------

| ``+`` can only join strings to strings. Use ``str()`` or an f-string.

.. code-block:: python

    age = 13
    print("I am " + str(age) + " years old")
    print(f"I am {age} years old")
    print("I am", age, "years old")

**Output:**

.. code-block:: text

    I am 13 years old
    I am 13 years old
    I am 13 years old


.. admonition:: Common mistakes
    :class: warning

    - ``"Age: " + 13`` is a ``TypeError``. Use ``str(13)`` or an f-string.
    - ``word[6]`` on a 6-letter word is an ``IndexError``; the last index is ``5``.
    - ``word.upper()`` does **not** change ``word``. Save the result: ``word = word.upper()``.
    - Mixing quotes: ``"Hello'`` is a ``SyntaxError``.

----

Extra Practice
==============

Fill in the code
----------------

.. fillin::

    word = "computer"

    # First letter
    first = word[@@0@@]

    # Last letter using a negative index
    last = word[@@-1@@]

    # Number of characters
    size = @@len@@(word)

    # Capital letters
    loud = word.@@upper@@()

    # Remove spaces from both ends of name
    clean_name = name.@@strip@@()

    # Turn a sentence into a list of words
    words = sentence.@@split@@()

.. fillin::

    word = "science"
    print(word[0])          # @@s@@
    print(word[-1])         # @@e@@
    print(word[0:3])        # @@sci@@
    print(word[3:])         # @@ence@@
    print(len(word))        # @@7@@
    print(word.count("c"))  # @@2@@
    print("ie" in word)     # @@True@@

Code cloze
----------

.. cloze:: python
    :instructions: Drag the words into the gaps to complete the username maker.
    :show-code:

    first = "  Olivia "
    last = "Smith"
    first = first.@@strip@@()
    username = first[:3] @@+@@ last[:3]
    username = username.@@lower@@()
    print(username)
    print(@@len@@(username))
    print(username.@@upper@@())

Code ordering
-------------

**Example 1:** Make a username from a name.

.. ordering::

    name = "Jack Brown"
    parts = name.split()
    username = parts[0][0] + parts[1]
    username = username.lower()
    print(username)

----

**Example 2:** Count the vowels in a word.

.. ordering::

    word = "education"
    count = 0
    for letter in word:
        if letter in "aeiou":
            count += 1
    print(count)

----

**Example 3:** Check if a word is a palindrome.

.. ordering::

    word = input("Enter a word: ")
    word = word.lower()
    if word == word[::-1]:
        print("Palindrome!")
    else:
        print("Not a palindrome")

Extra multiple choice questions
-------------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        ``word = "planet"``. What is ``word[2]``?

        [x] "a" | Correct! Counting from 0: p=0, l=1, a=2.
        [ ] "l" | Incorrect. Indexes start at 0.
        [ ] "n" | Incorrect.
        [ ] "pl" | Incorrect. One index gives one character.


    .. multichoice::

        ``word = "planet"``. What is ``word[1:4]``?

        [x] "lan" | Correct! It starts at index 1 and stops before index 4.
        [ ] "lane" | Incorrect. The stop index is not included.
        [ ] "plan" | Incorrect. Index 1 is "l".
        [ ] "ane" | Incorrect.


    .. multichoice::

        What does ``"ha" * 3`` give?

        [x] "hahaha" | Correct! * repeats a string.
        [ ] "ha3" | Incorrect.
        [ ] "ha ha ha" | Incorrect. No spaces are added.
        [ ] Error | Incorrect. Strings can be multiplied by integers.


    .. multichoice::

        What does ``"banana".count("a")`` give?

        [x] 3 | Correct!
        [ ] 2 | Incorrect. Count them again: b-a-n-a-n-a.
        [ ] 6 | Incorrect. 6 is the length.
        [ ] 1 | Incorrect.


    .. multichoice::

        Which line causes a ``TypeError``?

        [x] ``print("Score: " + 10)`` | Correct! You cannot join a string and an integer with +.
        [ ] ``print("Score: " + str(10))`` | Incorrect. str() makes this work.
        [ ] ``print("Score:", 10)`` | Incorrect. Commas can mix types.
        [ ] ``print(f"Score: {10}")`` | Incorrect. f-strings can include numbers.


    .. multichoice::

        What does ``"Hello World".split()`` give?

        [x] ["Hello", "World"] | Correct! split() breaks the string at spaces.
        [ ] "Hello", "World" | Incorrect. split() gives a list.
        [ ] ["H", "e", "l", "l", "o"] | Incorrect.
        [ ] "HelloWorld" | Incorrect.


    .. multichoice::

        ``name = "sam"`` then ``name.upper()``. What is ``name`` now?

        [x] "sam" | Correct! Strings cannot change; upper() makes a new string that was not saved.
        [ ] "SAM" | Incorrect. The result was not stored back in name.
        [ ] "Sam" | Incorrect.
        [ ] Error | Incorrect.


    .. multichoice::

        What does ``"python".find("z")`` give?

        [x] -1 | Correct! find() gives -1 when the text is not found.
        [ ] 0 | Incorrect.
        [ ] False | Incorrect.
        [ ] Error | Incorrect. find() does not raise an error.


    .. multichoice::

        What does ``"stressed"[::-1]`` give?

        [x] "desserts" | Correct! [::-1] reverses a string.
        [ ] "stressed" | Incorrect.
        [ ] "s" | Incorrect.
        [ ] Error | Incorrect.


    .. multichoice::

        Which method removes spaces from the start and end of a string?

        [x] ``strip()`` | Correct!
        [ ] ``split()`` | Incorrect. split() breaks a string into a list.
        [ ] ``replace()`` | Incorrect. replace() swaps text.
        [ ] ``trim()`` | Incorrect. Python strings do not have trim().
