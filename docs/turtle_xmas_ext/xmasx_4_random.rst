====================================================
Level 4: Random colours and places
====================================================

| So far your program draws exactly the same picture every time.
| At this level Python will make some choices for you **at random**: the colours of the balls and presents, and where the tree goes and how big it is.
| Each time you run the program, you get a different picture.

.. image:: images/ext4_random.png
    :width: 300px
    :alt: A Christmas scene with random ball and present colours

.. image:: images/ext4_random_b.png
    :width: 300px
    :alt: The same program run again, with different colours and the tree in a different place

| Two runs of the same program.

----

The random module
----------------------------------------

| Python's ``random`` module can pick random numbers and random items from a list. Load it at the top of your program, under ``import turtle``:

.. code-block:: python

    import turtle
    import random

| Two commands you will use:

.. list-table::
    :header-rows: 1
    :widths: 40 60

    * - Command
      - What it gives you
    * - ``random.randint(1, 6)``
      - A random **whole number** from 1 to 6. Both 1 and 6 can come up, like rolling a dice.
    * - ``random.choice(["red", "gold", "white"])``
      - One item picked at random from the list.

----

Random colours
----------------------------------------

| Make lists of colours near the top of your program, after the turtle set-up:

.. code-block:: python

    # ---------- colour lists ----------
    BALL_COLOURS = ["red", "gold", "deepskyblue", "magenta", "orange", "white"]
    BOX_COLOURS = ["red", "royalblue", "purple", "seagreen", "orange", "deeppink"]
    RIBBON_COLOURS = ["gold", "white", "lime", "silver"]

| A **list** stores several values in one variable, inside square brackets ``[ ]``.
| The names are in capitals to show they are **settings** that don't change while the program runs.

| In the ``tree`` function, change the colour of every ball to a random one:

.. code-block:: python

    ball(x - 70 * s, y + 60 * s, 18 * s, random.choice(BALL_COLOURS))
    ball(x - 20 * s, y + 80 * s, 18 * s, random.choice(BALL_COLOURS))
    # ... and the same for the other 8 balls

| And give each present random colours:

.. code-block:: python

    present(-230, -215, 50, random.choice(BOX_COLOURS), random.choice(RIBBON_COLOURS))

----

A random place and size
----------------------------------------

.. code-block:: python

    # ---------- one tree in a random place, at a random size ----------
    x = random.randint(-250, -50)
    s = random.randint(6, 10) / 10
    tree(x, -200, s)

| ``random.randint(-250, -50)`` picks an x somewhere on the left half of the snow.
| ``randint`` only gives whole numbers, but we want a scale like 0.6 or 0.9. So we pick a whole number from 6 to 10, then divide by 10. That gives 0.6, 0.7, 0.8, 0.9 or 1.0.

----

Check your understanding
----------------------------------------

.. multichoice::

    Which of these could ``random.randint(1, 6)`` **not** give?

    [ ] 1 | 1 can come up: both ends are included.
    [ ] 6 | 6 can come up: both ends are included.
    [x] 7 | Correct. 7 is outside the range 1 to 6.
    [ ] 3 | Any whole number from 1 to 6 can come up.

.. multichoice::

    What does ``random.choice(BALL_COLOURS)`` give?

    [x] One colour picked at random from the list | Correct.
    [ ] The whole list of colours | It picks just one item.
    [ ] A random number | ``random.randint`` gives numbers.
    [ ] The first colour in the list | It's random, so any colour in the list can come up.

.. multichoice::

    What values can ``random.randint(6, 10) / 10`` give?

    [ ] Any number between 6 and 10 | It is divided by 10.
    [x] 0.6, 0.7, 0.8, 0.9 or 1.0 | Correct.
    [ ] 0.6 or 1.0 only | Every whole number from 6 to 10 can be picked first.
    [ ] Numbers like 0.63 or 0.87 | ``randint`` only picks whole numbers, so after dividing by 10 there is only one decimal place.

.. fillin::

    To pick a random scale from 0.3 to 0.8:  random.randint(@@3@@, @@8@@) / 10
    To roll a dice:                          random.randint(@@1@@, @@6@@)

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Give the snowman a random x position from 120 to 260.
    2. Make each present a random size from 30 to 60.
    3. Make the star on the tree a random colour each time, from ``"gold"``, ``"yellow"`` and ``"white"``.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    snowman(random.randint(120, 260), -215, 1)

            .. tab-item:: Q2

                .. code-block:: python

                    present(-230, -215, random.randint(30, 60), random.choice(BOX_COLOURS), random.choice(RIBBON_COLOURS))

                | Do the same for the other two presents.

            .. tab-item:: Q3

                | Change the star line inside the ``tree`` function:

                .. code-block:: python

                    star(x, y + 323 * s, 19 * s, random.choice(["gold", "yellow", "white"]))

----

The program so far
----------------------------------------

| Download: :download:`ext4_random.py <files/ext4_random.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/ext4_random.py
        :language: python
