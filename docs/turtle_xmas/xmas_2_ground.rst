====================================================
Level 2: The snowy ground
====================================================

| At this level you will draw the white snow along the bottom of the screen.
| The snow is a big filled **rectangle**.

.. image:: images/step2_ground.png
    :width: 300px
    :align: center
    :alt: Dark blue sky with white snow along the bottom

----

Move without drawing: penup and goto
----------------------------------------

.. code-block:: python

    t.penup()
    t.goto(-350, -350)
    t.setheading(0)

| ``t.penup()`` lifts the pen, so the turtle moves **without** drawing a line.
| ``t.goto(-350, -350)`` jumps the turtle to the point x = -350, y = -350. That's the bottom-left corner of the screen.
| ``t.setheading(0)`` points the turtle to the right (east). 90 is up, 180 is left and 270 is down.

----

Fill a shape with colour
----------------------------------------

.. code-block:: python

    t.color("linen")
    t.begin_fill()
    t.pendown()

    # ... draw the shape here ...

    t.end_fill()

| ``t.color("linen")`` sets the colour for the lines and the fill. Linen is an off-white colour, so the snow stands out from the white snowman you will draw later.
| ``t.begin_fill()`` tells the turtle to remember the shape it is about to draw.
| ``t.pendown()`` puts the pen down so the turtle draws again.
| ``t.end_fill()`` colours in the shape drawn since ``begin_fill()``.

----

Draw the rectangle with a loop
----------------------------------------

| A rectangle has two long sides and two short sides. The pattern "long side, turn, short side, turn" happens **twice**.
| A ``for`` loop repeats the indented lines for us.

.. code-block:: python

    for i in range(2):
        t.forward(700)
        t.left(90)
        t.forward(170)
        t.left(90)

| ``range(2)`` means "repeat 2 times".
| The four indented lines are inside the loop. Python knows they belong to the loop because they are **indented** (moved in with the Tab key).
| The rectangle is 700 wide (the whole screen) and 170 high.

| Here is all the code for the snowy ground:

.. code-block:: python

    # ---------- snowy ground ----------
    t.penup()
    t.goto(-350, -350)
    t.setheading(0)
    t.color("linen")
    t.begin_fill()
    t.pendown()
    for i in range(2):
        t.forward(700)
        t.left(90)
        t.forward(170)
        t.left(90)
    t.end_fill()

----

Check your understanding
----------------------------------------

.. multichoice::

    Why do we use ``t.penup()`` before ``t.goto(-350, -350)``?

    [x] So the turtle doesn't draw a line as it moves to the corner | Correct.
    [ ] So the turtle moves faster | ``t.speed()`` controls speed.
    [ ] So the shape gets filled in | ``begin_fill()`` and ``end_fill()`` do that.
    [ ] So the turtle faces up | ``t.setheading(90)`` would do that.

.. multichoice::

    How many times do the four indented lines inside ``for i in range(2):`` run?

    [ ] 1 | ``range(2)`` repeats 2 times.
    [x] 2 | Correct. The loop draws two long sides and two short sides.
    [ ] 4 | There are 4 lines, but they run as a group 2 times.
    [ ] 8 | Each of the 4 lines runs 2 times, but the group repeats only 2 times.

.. multichoice::

    Which heading makes the turtle face **up**?

    [ ] 0 | 0 is right.
    [x] 90 | Correct.
    [ ] 180 | 180 is left.
    [ ] 270 | 270 is down.

| Put the lines in order to draw the filled snow. Click a line to change how far it is indented.

.. ordering:: python
    :show-code:
    :fixed: 3,4,8,10

    t.penup()
    t.goto(-350, -350)
    t.color("linen")
    t.begin_fill()
    t.pendown()
    for i in range(2):
        t.forward(700)
        t.left(90)
        t.forward(170)
        t.left(90)
    t.end_fill()

.. fillin::

    The snow starts at the bottom-left corner. x = @@-350@@, y = @@-350@@
    The snow is @@700@@ pixels wide and @@170@@ pixels high.
    The top of the snow is at y = -350 + 170 = @@-180@@

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Make the snow shorter: only 100 pixels high.
    2. Make the ground green grass instead of snow.
    3. Draw a white moon in the sky: a filled square 60 by 60 with its bottom-left corner at (200, 200).

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                | Change the short side from 170 to 100:

                .. code-block:: python

                    for i in range(2):
                        t.forward(700)
                        t.left(90)
                        t.forward(100)
                        t.left(90)

            .. tab-item:: Q2

                .. code-block:: python

                    t.color("green")

            .. tab-item:: Q3

                | A square has 4 equal sides, so the loop runs 4 times.

                .. code-block:: python

                    t.penup()
                    t.goto(200, 200)
                    t.setheading(0)
                    t.color("white")
                    t.begin_fill()
                    t.pendown()
                    for i in range(4):
                        t.forward(60)
                        t.left(90)
                    t.end_fill()

----

The program so far
----------------------------------------

| Download: :download:`step2_ground.py <files/step2_ground.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step2_ground.py
        :language: python
