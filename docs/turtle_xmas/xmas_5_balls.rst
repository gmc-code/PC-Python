====================================================
Level 5: Christmas balls
====================================================

| Now it's time to decorate the tree with coloured balls.
| A ball is just a big round **dot**.

.. image:: images/step5_balls.png
    :width: 300px
    :align: center
    :alt: The green tree decorated with red, gold, blue and pink balls

----

Drawing a dot
----------------------------------------

.. code-block:: python

    t.dot(18, "red")

| ``t.dot(size, colour)`` draws a filled circle where the turtle is.
| ``size`` is how wide the dot is in pixels. A bigger number makes a bigger dot.
| The dot is centred on the turtle, and the pen doesn't need to be down.

----

The ball function
----------------------------------------

.. code-block:: python

    def ball(x, y, size, colour):
        # a Christmas ball is just a big dot
        t.penup()
        t.goto(x, y)
        t.dot(size, colour)

| The function moves to (x, y) without drawing a line, then draws the dot.
| This function is only 3 lines long, but it means each ball now takes just one line.

----

Decorate the tree
----------------------------------------

| Add the balls **after** the tree layers, so they are drawn on top of the tree:

.. code-block:: python

    # ---------- hanging balls ----------
    ball(-150, -140, 18, "red")
    ball(-100, -120, 18, "gold")
    ball(-40, -135, 18, "deepskyblue")
    ball(0, -150, 18, "magenta")
    ball(-130, -70, 18, "deepskyblue")
    ball(-75, -55, 18, "red")
    ball(-25, -75, 18, "gold")
    ball(-110, 5, 16, "magenta")
    ball(-60, 15, 16, "red")
    ball(-85, 55, 14, "gold")

| The balls near the top are a little smaller (16 and 14), which makes the tree look more real.
| Use the coordinate grid on the :doc:`introduction page <xmas_introduction>` to plan where your balls go.

----

Check your understanding
----------------------------------------

.. multichoice::

    In ``t.dot(18, "red")``, what does the 18 mean?

    [x] The dot is 18 pixels wide | Correct.
    [ ] The dot is drawn at x = 18 | ``t.dot()`` draws where the turtle already is.
    [ ] 18 dots are drawn | Only one dot is drawn.
    [ ] The dot is drawn 18 pixels to the right | ``t.dot()`` doesn't move the turtle.

.. multichoice::

    What happens if the balls are drawn **before** the tree layers?

    [ ] Nothing changes | The order of drawing matters.
    [x] The tree is drawn on top and covers the balls | Correct. Later shapes cover earlier ones.
    [ ] The balls are drawn bigger | The size parameter controls that.
    [ ] Python shows an error | It runs, but you can't see the balls.

.. multichoice::

    Which line draws a **gold** ball **20** pixels wide at (-60, -100)?

    [ ] ``ball(20, -60, -100, "gold")`` | The size must be the third value, not the first.
    [ ] ``ball(-60, -100, "gold", 20)`` | The colour comes last, after the size.
    [x] ``ball(-60, -100, 20, "gold")`` | Correct: x, y, size, colour.
    [ ] ``ball(-100, -60, 20, "gold")`` | x and y are swapped.

.. gapfill::
    :instructions: Choose the right code for each gap:

    def ball(x, y, size, colour):
        t.@@penup|pendown|hideturtle@@()
        t.@@goto|forward|dot@@(x, y)
        t.@@dot|circle|goto@@(size, colour)

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Add three more balls of your own to the tree. Make sure they are inside the green part.
    2. Add a white snowflake dot in the sky at (250, 250), 10 pixels wide.
    3. **Challenge:** use a ``for`` loop to draw a row of 5 small white snowflakes across the sky, 100 pixels apart, starting at x = -300, y = 280.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                | Answers will vary. For example:

                .. code-block:: python

                    ball(-170, -150, 18, "orange")
                    ball(-90, -10, 16, "deepskyblue")
                    ball(-30, -110, 18, "white")

            .. tab-item:: Q2

                .. code-block:: python

                    ball(250, 250, 10, "white")

            .. tab-item:: Q3

                | Each time round the loop, ``x`` goes up by 100.

                .. code-block:: python

                    x = -300
                    for i in range(5):
                        ball(x, 280, 8, "white")
                        x = x + 100

----

The program so far
----------------------------------------

| Download: :download:`step5_balls.py <files/step5_balls.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step5_balls.py
        :language: python
