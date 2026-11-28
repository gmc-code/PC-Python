==========================
Identity operators
==========================

| **Identity** operators check whether two variables point to the **same object** in the computer's memory.
| This is different from ``==``, which checks whether two values **look the same**.

| At Year 7 to 9 level, the main use of ``is`` is checking for ``None``: ``if result is None:``

----

Syntax Summary
==============

.. list-table::
    :widths: 15 40 25 20
    :header-rows: 1

    *   - **Operator**
        - **Gives True when...**
        - **Example**
        - **Typical use**
    *   - ``is``
        - both names refer to the **same object**
        - ``x is y``
        - ``if value is None:``
    *   - ``is not``
        - the names refer to **different objects**
        - ``x is not y``
        - ``if value is not None:``
    *   - ``id()``
        - (function) shows an object's identity number
        - ``id(x)``
        - checking if two names share an object

.. admonition:: ``==`` vs ``is``
    :class: tip

    - ``==`` asks: "do these have the **same value**?" (two copies of the same book)
    - ``is`` asks: "are these the **same object**?" (the one book itself)

    Use ``==`` to compare numbers, strings and lists. Use ``is`` for ``None``, ``True`` and ``False``.

----

Same value, different objects
=============================

| Two lists can contain the same items but be two separate lists.

.. code-block:: python

    list_a = [1, 2, 3]
    list_b = [1, 2, 3]
    list_c = list_a          # list_c is another name for list_a

    print(list_a == list_b)  # same values?
    print(list_a is list_b)  # same object?
    print(list_a is list_c)

**Output:**

.. code-block:: text

    True
    False
    True


Why it matters
--------------

| When two names point to the same list, changing one changes the other.

.. code-block:: python

    list_a = [1, 2, 3]
    list_c = list_a
    list_c.append(4)

    print(list_a)            # list_a changed too!
    print(list_a is list_c)

    list_d = list_a.copy()   # a real copy
    list_d.append(5)
    print(list_a)
    print(list_d)
    print(list_a is list_d)

**Output:**

.. code-block:: text

    [1, 2, 3, 4]
    True
    [1, 2, 3, 4]
    [1, 2, 3, 4, 5]
    False


----

Checking for ``None``
=====================

| ``None`` means "no value". There is only one ``None`` object, so ``is`` is the correct test.

.. code-block:: python

    def find_name(names, letter):
        for name in names:
            if name.startswith(letter):
                return name
        return None

    result = find_name(["Ava", "Ben", "Cara"], "B")
    if result is not None:
        print("Found:", result)

    result = find_name(["Ava", "Ben", "Cara"], "Z")
    if result is None:
        print("No name found")

**Output:**

.. code-block:: text

    Found: Ben
    No name found


----

Using ``id()``
==============

.. code-block:: python

    x = [10, 20]
    y = x
    z = [10, 20]

    print(id(x) == id(y))
    print(id(x) == id(z))

**Output:**

.. code-block:: text

    True
    False


.. admonition:: Common mistakes
    :class: warning

    - Do not use ``is`` to compare numbers or strings, e.g. ``if score is 10:``. Use ``==``.
      Python gives a ``SyntaxWarning`` for this.
    - ``b = a`` does **not** copy a list. Use ``a.copy()`` or ``list(a)``.

| Download all the worked examples on this page as one file: :download:`operators_identity_examples.py <pythonfiles/operators_identity_examples.py>`


----

Practice
========

Fill in the code
----------------

.. fillin::

    # Check if answer has no value
    if answer @@is@@ None:
        print("No answer yet")

    # Check that result has a value
    if result @@is not@@ None:
        print(result)

    # Make a real copy of the list
    backup = scores.@@copy@@()

.. fillin::

    a = [1, 2]
    b = [1, 2]
    c = a
    print(a == b)    # @@True@@
    print(a is b)    # @@False@@
    print(a is c)    # @@True@@

Code ordering
-------------

**Example 1:** Show that two names share one list.

.. ordering::

    team = ["Ava", "Ben"]
    same_team = team
    same_team.append("Cara")
    print(team)
    print(team is same_team)

Multiple choice questions
-------------------------

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What does ``is`` check?

        [x] Whether two names refer to the same object | Correct!
        [ ] Whether two values are equal | Incorrect. That is ==.
        [ ] Whether a value is in a list | Incorrect. That is in.
        [ ] Whether a variable exists | Incorrect.


    .. multichoice::

        ``a = [1, 2]`` and ``b = [1, 2]``. What is ``a is b``?

        [x] False | Correct! They have the same values but are two separate lists.
        [ ] True | Incorrect. == would be True, but is checks for the same object.
        [ ] Error | Incorrect. This is valid code.
        [ ] [1, 2] | Incorrect. is gives True or False.


    .. multichoice::

        Which is the best way to check if ``result`` has no value?

        [x] ``if result is None:`` | Correct!
        [ ] ``if result = None:`` | Incorrect. = is assignment.
        [ ] ``if result is "None":`` | Incorrect. "None" is a string, not None.
        [ ] ``if None:`` | Incorrect. This does not check result.


    .. multichoice::

        ``a = [1, 2]``, ``b = a``, then ``b.append(3)``. What is ``a``?

        [x] [1, 2, 3] | Correct! a and b are the same list.
        [ ] [1, 2] | Incorrect. b = a does not make a copy.
        [ ] [3] | Incorrect.
        [ ] Error | Incorrect. This is valid code.


    .. multichoice::

        How do you make a separate copy of the list ``a``?

        [x] ``b = a.copy()`` | Correct!
        [ ] ``b = a`` | Incorrect. This makes another name for the same list.
        [ ] ``b is a`` | Incorrect. This is a comparison.
        [ ] ``b == a`` | Incorrect. This is a comparison.


    .. multichoice::

        Which should you use to compare two scores?

        [x] ``==`` | Correct! Compare values with ==.
        [ ] ``is`` | Incorrect. is is for checking the same object, such as None.
        [ ] ``in`` | Incorrect. in checks membership.
        [ ] ``=`` | Incorrect. = assigns.
