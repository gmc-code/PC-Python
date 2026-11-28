==========================
Bytearrays
==========================

| `bytearray` objects in Python can be modified.
| The difference between bytes() and bytearray() is that bytes() returns an object that cannot be modified, and bytearray() returns an object that can be modified.

Syntax:

.. py:method:: bytearray = bytearray(x, encoding, error)

    Returns a bytearray object. It can create empty bytearray object of the specified size or convert objects into bytearray objects.

    :param x: If x is an integer, an empty bytearray object of the specified size will be created.
    :param x: If x is a String, the encoding is required.
    :param x: If x is an iterable, such as a list, it must be of integers from 0 to 255.
    :param encoding:  The encoding of the string such as 'utf-8'
    :param error: Specifies what to do if the encoding fails.

| An example is below.

.. code-block:: python

    x = bytearray(4)
    print(x)
    # Output is bytearray(b'\x00\x00\x00\x00')

.. code-block:: python

    x = bytearray("abc123", "utf-8")
    print(x)
    # Output is bytearray(b'abc123')

Syntax Summary
--------------

``ba = bytearray(b"cat")`` is used in the examples below. These methods **change** the bytearray itself.

.. list-table::
    :widths: 34 34 32
    :header-rows: 1

    *   - **Syntax**
        - **Example**
        - **ba becomes**
    *   - ``bytearray(b"...")``
        - ``ba = bytearray(b"cat")``
        - ``bytearray(b'cat')``
    *   - ``bytearray(n)``
        - ``bytearray(2)``
        - ``bytearray(b'\x00\x00')``
    *   - ``ba[i] = n``
        - ``ba[0] = ord("b")``
        - ``bytearray(b'bat')``
    *   - ``.append(n)``
        - ``ba.append(ord("s"))``
        - ``bytearray(b'cats')``
    *   - ``.extend(data)``
        - ``ba.extend(b"fish")``
        - ``bytearray(b'catfish')``
    *   - ``.insert(i, n)``
        - ``ba.insert(0, ord("s"))``
        - ``bytearray(b'scat')``
    *   - ``.pop()``
        - ``ba.pop()``
        - returns ``116``; ``bytearray(b'ca')``
    *   - ``.remove(n)``
        - ``ba.remove(ord("a"))``
        - ``bytearray(b'ct')``
    *   - ``.reverse()``
        - ``ba.reverse()``
        - ``bytearray(b'tac')``
    *   - ``.clear()``
        - ``ba.clear()``
        - ``bytearray(b'')``
    *   - ``.decode()``
        - ``ba.decode()``
        - returns ``'cat'``
    *   - ``bytes(ba)``
        - ``bytes(ba)``
        - returns ``b'cat'`` (a fixed copy)

----

bytearray Methods
-----------------------

The `bytearray` type in Python provides a variety of methods for manipulating and interacting with byte data. Below are some commonly used methods:

----

append
----------------

.. py:method:: append(x)

    Append a single byte to the end of the bytearray.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67])
        my_ba.append(68)
        print(my_ba)
        # Output is bytearray(b'ABCD')

----

append
----------------

.. py:method:: extend(iterable)

    Extend the bytearray by appending elements from the iterable.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67])
        my_ba.extend([68, 69])
        print(my_ba)
        # Output is bytearray(b'ABCDE')

----

append
----------------

.. py:method:: insert(i, x)

    Insert a single byte at a given position.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67])
        my_ba.insert(1, 68)
        print(my_ba)
        # Output is bytearray(b'ADBC')

----

append
----------------

.. py:method:: remove(x)

    Remove the first occurrence of a byte.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67, 66])
        my_ba.remove(66)
        print(my_ba)
        # Output is bytearray(b'ACB')

----

append
----------------

.. py:method:: pop([i])

    Remove and return a byte at a given position. If no index is specified, removes and returns the last byte.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67])
        byte = my_ba.pop(1)
        print(byte)
        # Output is 66
        print(my_ba)
        # Output is bytearray(b'AC')

----

append
----------------

.. py:method:: clear()

    Remove all bytes from the bytearray.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67])
        my_ba.clear()
        print(my_ba)
        # Output is bytearray(b'')

----

append
----------------

.. py:method:: count(x)

    Return the number of occurrences of a byte.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67, 66])
        count = my_ba.count(66)
        print(count)
        # Output is 2

----

append
----------------

.. py:method:: find(sub[, start[, end]])

    Return the lowest index where the subsequence is found.

    Example:

    .. code-block:: python

        my_ba = bytearray(b'Hello, World!')
        index = my_ba.find(b'World')
        print(index)
        # Output is 7

----

append
----------------

.. py:method:: reverse()

    Reverse the bytes in place.

    Example:

    .. code-block:: python

        my_ba = bytearray([65, 66, 67])
        my_ba.reverse()
        print(my_ba)
        # Output is bytearray(b'CBA')

----

append
----------------

.. py:method:: decode(encoding='utf-8', errors='strict')

    Decode the bytearray to a string using the specified encoding.

    Example:

    .. code-block:: python

        my_ba = bytearray(b'Hello, World!')
        string = my_ba.decode('utf-8')
        print(string)
        # Output is Hello, World!

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`bytearrays2_examples.py <pythonfiles/bytearrays2_examples.py>`

.. code-block:: python

    ba = bytearray(b"cat")
    ba[0] = ord("b")
    print(ba)
    ba.append(ord("s"))
    print(ba)
    ba.extend(b"!!")
    print(ba)
    ba.reverse()
    print(ba.decode())
    last = ba.pop()
    print(last, chr(last))
    print(bytes(ba))

**Output:**

.. code-block:: text

    bytearray(b'bat')
    bytearray(b'bats')
    bytearray(b'bats!!')
    !!stab
    98 b
    b'!!sta'


----

Practice
--------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    ba = bytearray(b"pen")

    # Change the first letter to t
    ba[@@0@@] = ord("t")

    # Add the letter s on the end
    ba.@@append@@(ord("s"))

    # Add b"ny" on the end
    ba.@@extend@@(b"ny")

    # Turn it into a string
    word = ba.@@decode@@()

Multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 4


    .. multichoice::

        ``ba = bytearray(b"hat")`` then ``ba[0] = ord("c")``. What is ``ba.decode()``?

        [x] "cat" | Correct!
        [ ] "hat" | Incorrect. bytearrays can be changed.
        [ ] "chat" | Incorrect.
        [ ] Error | Incorrect.


    .. multichoice::

        What must you give to ``ba.append()``?

        [x] One integer from 0 to 255 | Correct! e.g. ba.append(ord("s")).
        [ ] A string | Incorrect.
        [ ] A list of strings | Incorrect.
        [ ] Nothing | Incorrect.


    .. multichoice::

        Which method adds several bytes to the end?

        [x] ``extend()`` | Correct!
        [ ] ``append()`` | Incorrect. append() adds one value.
        [ ] ``insert()`` | Incorrect.
        [ ] ``add()`` | Incorrect.


    .. multichoice::

        ``ba = bytearray(b"abc")``. What does ``ba.pop()`` return?

        [x] 99 | Correct! It removes the last byte (c = 99) and returns it.
        [ ] "c" | Incorrect. Bytes are integers.
        [ ] b"c" | Incorrect.
        [ ] bytearray(b"ab") | Incorrect. That is what ba becomes.
