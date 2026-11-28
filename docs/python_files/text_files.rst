==========================
Text files
==========================

| See: https://www.w3schools.com/python/python_ref_file.asp
| See: https://www.w3schools.com/python/python_file_handling.asp

| See: https://docs.python.org/3/library/functions.html#open
| See: https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files

| Corey Schafer video See: https://www.youtube.com/watch?v=Uh2ebFW8OYM&list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7&index=11
| Socratica video See: https://www.youtube.com/watch?v=4mX0uPQFLDU&list=RDCMUCW6TXMZ5Pq6yL6_k5NZ2e0Q&index=7

| Download the test text file :download:`12days.txt <files/12days.txt>`

Syntax Summary
--------------

.. code-block:: python

    with open("files/notes.txt", "r", encoding="utf-8") as f:   # file closes automatically
        text = f.read()

.. list-table:: File modes
    :widths: 14 46 40
    :header-rows: 1

    *   - **Mode**
        - **Meaning**
        - **If the file does not exist...**
    *   - ``"r"``
        - read (the default)
        - ``FileNotFoundError``
    *   - ``"w"``
        - write: **wipes** the file first
        - creates it
    *   - ``"a"``
        - append: adds to the end
        - creates it
    *   - ``"x"``
        - create a new file only
        - creates it (error if it already exists)
    *   - ``"r+"``
        - read and write
        - ``FileNotFoundError``
    *   - ``"rb"`` / ``"wb"``
        - binary (images, sound)
        -

.. list-table:: Reading and writing
    :widths: 32 36 32
    :header-rows: 1

    *   - **Syntax**
        - **Gives / does**
        - **Best for**
    *   - ``f.read()``
        - the whole file as **one string**
        - small files
    *   - ``f.read(10)``
        - the next 10 characters
        - reading in pieces
    *   - ``f.readline()``
        - the next line (with ``\n``)
        - reading a header line
    *   - ``f.readlines()``
        - a **list** of lines (each with ``\n``)
        - when you need indexes
    *   - ``f.read().splitlines()``
        - a list of lines **without** ``\n``
        - clean lists of lines
    *   - ``for line in f:``
        - one line at a time
        - big files
    *   - ``line.strip()``
        - removes ``\n`` and spaces
        - cleaning each line
    *   - ``f.write("text\n")``
        - writes a string (add your own ``\n``)
        - writing lines
    *   - ``f.writelines(list)``
        - writes every string in a list
        - writing many lines
    *   - ``print(x, file=f)``
        - writes like print does (adds ``\n``)
        - quick output
    *   - ``os.path.exists(path)``
        - ``True`` if the file is there
        - checking before reading

.. admonition:: Remember
    :class: tip

    - Use ``with open(...) as f:`` so the file is always closed, even if there is an error.
    - Everything read from a text file is a **string**. Use ``int()`` or ``float()`` for numbers.
    - ``write()`` only accepts strings: ``f.write(str(score))``.
    - Paths like ``"files/12days.txt"`` are relative to the folder the program is **run** from.

----

Reading files
--------------------------

| The code below opens a file for reading, reads the file, prints the file contents, then closes the file.
| ``f`` is commonly used to refer to the file object from opening a file.

.. code-block:: python
    
    filepath = "files/12days.txt"
    f = open(filepath, "r")
    print(f.read())
    f.close()

| The syntax used in each line of the code above is described below.

----
 
Open file:
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Use the ``open()`` function to open a file.

| The most used syntax is:

.. py:function:: open(file, mode='r')

    :param file: a string for the file path to the file from the current directory.
    :param mode: a string; "r" to read; "w" to write; "a" to append; "r+" to read and write; "b" for binary; "t" for text. Defaults are "rt" for read text.

    | Open file and return a corresponding file object.

| The recommended syntax is:

.. py:function:: open(file, mode='r', encoding="utf-8")


| For advanced parameter usage see: https://docs.python.org/3/library/functions.html#open
| The full Syntax for advanced use:

.. py:function:: open(file, mode='r', buffering=- 1, encoding=None, errors=None, newline=None, closefd=True, opener=None)

    :param file: a string for the file path to the file from the current directory.
    :param mode: a string; "r" to read; "w" to write; "a" to append; "r+" to read and write; "b" for binary; "t" for text. Defaults are "rt" for read text.
    :param buffering: an optional integer used to set the buffering policy.
    :param encoding: defaults to system; "utf-8" is recommended; see: https://docs.python.org/3/library/codecs.html#standard-encodings
    :param errors: an optional string that specifies how encoding and decoding errors are to be handled.
    :param newline: a string; can be None, '', '\n', '\r', or '\r\n'
    :param closefd: if a filename is given closefd must be True otherwise, an error will be raised.
    :param opener: A custom opener can be used by passing a callable as opener.

    | Open file and return a corresponding file object.

----

Close file
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Use the ``close()`` method to close the file object after opening it.

Syntax:

.. py:function:: f.close()


----

Read method
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Use the ``read`` method to read the whole of a small file.

Syntax:

.. py:function:: fileobject.read(size)

    :param size: the number of characters (in text mode) or bytes (in binary mode) that are read; default 0 or omitted for whole file.

----

Context manager approach
--------------------------

| The recommended approach for opening files is to use a context manager, **"with ... as ..."**, so that the file is closed automatically.
| See: https://realpython.com/python-with-statement/
| The code below reads the whole file and prints it.

.. code-block:: python
    
    filepath = "files/12days.txt"
    with open(filepath, "r") as f:
        f_contents = f.read()
        print(f_contents)

----

Readlines
--------------------------

| To read all the lines of a file into a list, list(f) or f.readlines() can be used.
| Use readlines to create a list of lines of the file.

Syntax:

.. py:function:: f.readlines(size)

    :param size: optional; the number of characters or bytes returned exceed the size number, no more lines will be returned after that are returned.


.. code-block:: python
    
    filepath = "files/12days.txt"
    with open(filepath, "r") as f:
        f_contents = f.readlines()
        print(f_contents)

| The code above prints a list of lines returned by ``f.readlines()``.

.. code-block::

    ['1 partridge in a pear tree\n', '2 turtle-doves\n', ...]

----

Iterating through the file
-----------------------------

| Use ``for line in f`` to efficiently iterate over the lines of the file.
| This prints each line.

.. code-block:: python
    
    filepath = "files/12days.txt"
    with open(filepath, "r") as f:
        for f_line in f:
            print(f_line, end="")


----
 
Write to a file
-----------------------------

| Use ``w`` as the mode to write to a file.
| The code below writes "Test" to the file called "new_file.txt".
| If the file exists, it overwrites it.
| If the file doesn't exist, it creates it.

.. code-block:: python
    
    filepath = "files/new_file.txt"
    with open(filepath, "w") as f:
        f.write("Test")


----
 

Appending to a text file
-----------------------------

| Use ``a`` as the mode to append to the end of a file.
| If the file exists, it appends it.
| If the file doesn't exist, it creates it.

| In the code below, the file is first opened in "w" mode to clear it and write to it.
| Then the file is opened in "a" mode to add text to the end of it.
| "\n" add a line ending to put the second text on a next line.


.. code-block:: python
    
    filepath = "files/new_file.txt"
    # overwrite file if it exists
    with open(filepath, "w") as f:
        f.write("Test 1")
    # open again for appending
    with open(filepath, "a") as f:
        f.write("\nTest 2")

----

Copying parts of a text file
-----------------------------

| In the code below, rf is the read file object.
| wf is the file object for writing.
| Multiple lines can be written to the same file within the **with open** context manager.

| The code below copies each line of the file **12days.txt** to the file **12days_copy.txt**.

.. code-block:: python
    
    rfilepath = "files/12days.txt"
    wfilepath = "files/12days_copy.txt"
    with open(rfilepath, "r") as rf:
        with open(wfilepath, "w") as wf:
            for line in rf:
                wf.write(line)

.. code-block:: 

    1 partridge in a pear tree
    2 turtle-doves
    3 French hens
    ...

| Every second line can be copied by enumerating the file object, rf, then using the modulus operator, %, to get every second line.

.. code-block:: python

    step = 2
    rfilepath = "files/12days.txt"
    wfilepath = "files/12days_copy.txt"
    with open(rfilepath, "r") as rf:
        with open(wfilepath, "w") as wf:
            for lineno, f_line in enumerate(rf):
                if lineno % step == 0:
                    wf.write(f_line)

.. code-block:: 

    1 partridge in a pear tree
    3 French hens
    5 golden rings
    ...

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`text_files_examples.py <files/text_files_examples.py>`

Example 1: Three ways to read the same file
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    path = "files/12days.txt"

    with open(path, "r", encoding="utf-8") as f:
        whole = f.read()
    print(len(whole), "characters")

    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    print(lines[:2])

    with open(path, "r", encoding="utf-8") as f:
        clean = f.read().splitlines()
    print(clean[:2])

**Output:**

.. code-block:: text

    214 characters
    ['1 partridge in a pear tree\n', '2 turtle-doves\n']
    ['1 partridge in a pear tree', '2 turtle-doves']


Example 2: Processing each line
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Each line of ``12days.txt`` starts with a number, then the gift.

.. code-block:: python

    total_gifts = 0
    with open("files/12days.txt", "r", encoding="utf-8") as f:
        for line in f:
            number, gift = line.strip().split(" ", 1)
            total_gifts += int(number)
            if int(number) % 4 == 0:
                print(f"Day {number}: {gift}")
    print("Gifts on day 12 alone:", total_gifts)

**Output:**

.. code-block:: text

    Day 4: calling birds
    Day 8: maids a-milking
    Day 12: drummers drumming
    Gifts on day 12 alone: 78


Example 3: Searching a file
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    word = "a-"
    with open("files/12days.txt", "r", encoding="utf-8") as f:
        matches = [line.strip() for line in f if word in line]
    print(f"Lines containing {word!r}:")
    for m in matches:
        print(" ", m)

**Output:**

.. code-block:: text

    Lines containing 'a-':
      6 geese a-laying
      7 swans a-swimming
      8 maids a-milking
      10 lords a-leaping


Example 4: Writing a list of lines
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    scores = [("Ava", 88), ("Ben", 72), ("Cara", 95)]

    with open("files/scores.txt", "w", encoding="utf-8") as f:
        for name, score in scores:
            f.write(f"{name},{score}\n")

    with open("files/scores.txt", "r", encoding="utf-8") as f:
        print(f.read())

**Output:**

.. code-block:: text

    Ava,88
    Ben,72
    Cara,95


Example 5: Reading numbers back in
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    with open("files/numbers.txt", "w", encoding="utf-8") as f:
        f.write("12\n7\n30\n5\n")

    with open("files/numbers.txt", "r", encoding="utf-8") as f:
        numbers = [int(line) for line in f]

    print(numbers)
    print("Total:", sum(numbers), "Average:", sum(numbers) / len(numbers))

**Output:**

.. code-block:: text

    [12, 7, 30, 5]
    Total: 54 Average: 13.5


Example 6: Appending to a log
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    with open("files/log.txt", "w", encoding="utf-8") as f:
        f.write("Program started\n")

    for event in ["Level 1 complete", "Level 2 complete"]:
        with open("files/log.txt", "a", encoding="utf-8") as f:
            f.write(event + "\n")

    with open("files/log.txt", "r", encoding="utf-8") as f:
        print(f.read(), end="")

**Output:**

.. code-block:: text

    Program started
    Level 1 complete
    Level 2 complete


Example 7: Handling a missing file
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import os

    path = "files/high_score.txt"
    if os.path.exists(path):
        with open(path) as f:
            high = int(f.read())
    else:
        high = 0
    print("High score:", high)

    try:
        with open("files/missing.txt") as f:
            print(f.read())
    except FileNotFoundError:
        print("missing.txt was not found")

**Output:**

.. code-block:: text

    High score: 0
    missing.txt was not found


Example 8: Saving and loading a high score
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def save_high_score(score):
        with open("files/high_score.txt", "w") as f:
            f.write(str(score))

    def load_high_score():
        try:
            with open("files/high_score.txt") as f:
                return int(f.read())
        except (FileNotFoundError, ValueError):
            return 0

    print(load_high_score())
    save_high_score(420)
    print(load_high_score())

**Output:**

.. code-block:: text

    0
    420


.. admonition:: Common mistakes
    :class: warning

    - Opening with ``"w"`` when you meant ``"a"`` wipes everything already in the file.
    - Forgetting ``\n`` when writing, so all the lines join together.
    - ``f.write(42)`` is a ``TypeError``; write ``str(42)``.
    - Reading the file twice inside one ``with`` block: the second ``read()`` gives ``""`` because you are already at the end.
    - Lines from ``readlines()`` end in ``\n``, so ``"cat\n" == "cat"`` is ``False``. Use ``strip()``.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    # Open the file for reading so it closes automatically
    @@with@@ open("files/12days.txt", @@"r"@@) @@as@@ f:
        contents = f.@@read@@()

    # Open a file to add to the end of it
    with open("files/log.txt", @@"a"@@) as f:
        f.@@write@@("Saved\n")

.. fillin::

    # Which mode? r, w or a
    # Read an existing story                      @@r@@
    # Start a brand new results file              @@w@@
    # Add today's entry to the end of a diary     @@a@@

.. fillin::

    # Assume the file holds the 3 lines: cat / dog / emu
    with open("pets.txt") as f:
        lines = f.read().splitlines()
    print(len(lines))       # @@3@@
    print(lines[1])         # @@dog@@
    print(lines[-1][0])     # @@e@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to copy only the even days to a new file.
    :show-code:

    @@with@@ open("files/12days.txt", "r") as rf:
        with open("files/even_days.txt", @@"w"@@) as wf:
            @@for@@ line in rf:
                number = int(line.@@split@@()[0])
                if number % 2 == 0:
                    wf.@@write@@(line)

Code ordering
~~~~~~~~~~~~~

**Example 1:** Count the lines in a file.

.. ordering::

    count = 0
    with open("files/12days.txt", "r") as f:
        for line in f:
            count += 1
    print(count, "lines")

----

**Example 2:** Write three names to a file, then read them back.

.. ordering::

    names = ["Ava", "Ben", "Cara"]
    with open("files/names.txt", "w") as f:
        for name in names:
            f.write(name + "\n")
    with open("files/names.txt", "r") as f:
        print(f.read())

Extra multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which mode wipes a file and starts it again?

        [x] "w" | Correct!
        [ ] "a" | Incorrect. "a" adds to the end.
        [ ] "r" | Incorrect. "r" only reads.
        [ ] "x" | Incorrect. "x" refuses if the file already exists.


    .. multichoice::

        What is the main reason to use ``with open(...) as f:``?

        [x] The file is closed automatically | Correct!
        [ ] It reads faster | Incorrect.
        [ ] It allows writing numbers | Incorrect.
        [ ] It creates a backup | Incorrect.


    .. multichoice::

        What type does ``f.read()`` return?

        [x] str | Correct! Text files always give strings.
        [ ] list | Incorrect. readlines() gives a list.
        [ ] int | Incorrect.
        [ ] bytes | Incorrect. Only in binary mode.


    .. multichoice::

        What does ``f.readlines()`` return?

        [x] A list of lines, each ending in a newline | Correct!
        [ ] One long string | Incorrect. That is read().
        [ ] The first line only | Incorrect. That is readline().
        [ ] The number of lines | Incorrect.


    .. multichoice::

        What happens when you open a missing file with mode "r"?

        [x] FileNotFoundError | Correct!
        [ ] An empty file is created | Incorrect. That happens with "w" or "a".
        [ ] It returns an empty string | Incorrect.
        [ ] Nothing happens | Incorrect.


    .. multichoice::

        Why does ``f.write(100)`` fail?

        [x] write() only accepts strings | Correct! Use f.write(str(100)).
        [ ] 100 is too big | Incorrect.
        [ ] The file is read-only | Incorrect.
        [ ] write() needs two arguments | Incorrect.


    .. multichoice::

        Which removes the newline from the end of ``line``?

        [x] ``line.strip()`` | Correct!
        [ ] ``line.split()`` | Incorrect. That makes a list of words.
        [ ] ``line.read()`` | Incorrect. Strings do not have read().
        [ ] ``line.close()`` | Incorrect.


    .. multichoice::

        Which loop is best for a very large file?

        [x] ``for line in f:`` | Correct! It reads one line at a time.
        [ ] ``for line in f.read():`` | Incorrect. That loops over single characters.
        [ ] ``while f:`` | Incorrect.
        [ ] ``for line in f.readlines():`` | Incorrect. It works but loads the whole file first.
