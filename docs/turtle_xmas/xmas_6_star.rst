====================================================
Level 6: The star on top
====================================================

| Every Christmas tree needs a star on top.
| At this level you will draw a gold 5-pointed star using a loop and the right turning angle.

.. image:: images/step6_star.png
    :width: 300px
    :align: center
    :alt: The decorated tree with a gold star on top

----

How the star is drawn
----------------------------------------

| You might think a star is 5 long lines that cross over each other, with a turn of 144 degrees at each point.
| That draws a star shape, but on Windows the **middle of the star is not filled in**. Where lines cross, the turtle can't tell which parts are inside the shape.
| So instead we draw just the **outline** of the star: **10 short sides** that never cross.

| Going round the star, the turtle does the same two moves 5 times:

* at each **star point** it turns **right 144** degrees (a sharp turn)
* at each **inner corner** it turns **left 72** degrees (bending back out)

.. code-block:: python

    for i in range(5):
        t.forward(side)
        t.left(72)        # inner corner
        t.forward(side)
        t.right(144)      # star point

| Each time round the loop the turtle turns 144 right and 72 left, so it turns 144 - 72 = 72 degrees right overall.
| After 5 times it has turned 5 × 72 = **360** degrees: all the way round, back where it started.

.. image:: images/star_angles_diagram.png
    :width: 700px
    :align: center
    :alt: A star outline showing the right turn of 144 degrees at a star point, the left turn of 72 degrees at an inner corner, and the sums 144 - 72 = 72 and 5 × 72 = 360

----

The star function
----------------------------------------

.. code-block:: python

    def star(x, y, side, colour):
        # a 5-pointed star; (x, y) is its top point
        t.penup()
        t.goto(x, y)
        t.setheading(-72)                 # face down-right so the star is upright
        t.color(colour)
        t.begin_fill()
        t.pendown()
        for i in range(5):
            t.forward(side)
            t.left(72)                    # inner corner
            t.forward(side)
            t.right(144)                  # star point
        t.end_fill()

| ``t.goto(x, y)`` starts the turtle at the **top point** of the star.
| ``t.setheading(-72)`` points the turtle down and to the right, along the first side of the star. A negative heading turns clockwise from facing right, so -72 is 72 degrees below facing right. This makes the star the right way up.
| ``side`` is the length of each of the 10 short sides. A bigger number makes a bigger star. The whole star is about 2.6 times as wide as one side.

----

Put the star on the tree
----------------------------------------

| The top of the tree is at y = 90. Putting the star's top point at y = 123 makes the star sit over the tip of the tree.
| Add this line after the tree layers:

.. code-block:: python

    # ---------- star on top ----------
    star(-80, 123, 19, "gold")

----

Check your understanding
----------------------------------------

.. multichoice::

    How many degrees does the turtle turn at each **star point**?

    [ ] 72 | 72 is the turn at each inner corner, and it is a left turn.
    [x] 144 right | Correct. The points are sharp turns.
    [ ] 90 | 90 makes a square corner.
    [ ] 360 | Turning 360 brings the turtle back to facing the same way.

.. multichoice::

    Why do we draw 10 short sides instead of 5 long crossing lines?

    [x] So the whole star gets filled in, including the middle | Correct. Crossing lines can leave the middle empty.
    [ ] Because it is shorter code | The 10-side loop is slightly longer.
    [ ] Because turtles can't draw long lines | Turtles can draw any length.
    [ ] To make the star bigger | ``side`` sets how big it is.

.. multichoice::

    Why does the star start with ``t.setheading(-72)``?

    [x] So the first side goes down-right from the top point and the star is the right way up | Correct. Without it, the star would be tilted.
    [ ] So the star is filled in | ``begin_fill()`` and ``end_fill()`` do that.
    [ ] So the turtle doesn't draw a line as it moves | ``penup()`` does that.
    [ ] So the star is gold | ``t.color(colour)`` does that.

.. multichoice::

    What would ``star(250, 280, 12, "white")`` draw?

    [ ] A big gold star on the tree | Check the colour and position.
    [x] A small white star up in the top-right sky | Correct.
    [ ] A white star at the bottom-left | Positive x and y are the top-right.
    [ ] 12 white stars | One call draws one star. 12 is the length of each side.

.. fillin::

    Each time round the loop the turtle turns right 144 and left 72.
    Overall it turns 144 - 72 = @@72@@ degrees right each time.
    The loop runs @@5@@ times, so it turns 5 × 72 = @@360@@ degrees in total.
    The star has 5 × 2 = @@10@@ short sides.

| Drag the right words and numbers into the star loop.

.. cloze:: python

    for i in range(@@5@@):
        t.forward(side)
        t.@@left@@(@@72@@)
        t.forward(side)
        t.@@right@@(@@144@@)

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Make the star bigger (side 26) and change its colour to ``"yellow"``. Move its top point up to y = 140 so it still sits on the tree.
    2. Add three small white stars in the sky (side 8 to 12) wherever you like.
    3. **Challenge:** use a ``for`` loop to draw a row of 4 small white stars (side 10) across the sky, 120 pixels apart, starting at (-240, 290).

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    star(-80, 140, 26, "yellow")

            .. tab-item:: Q2

                | Answers will vary. For example:

                .. code-block:: python

                    star(200, 290, 10, "white")
                    star(-250, 260, 8, "white")
                    star(50, 230, 12, "white")

            .. tab-item:: Q3

                | Each time round the loop, ``x`` goes up by 120.

                .. code-block:: python

                    x = -240
                    for i in range(4):
                        star(x, 290, 10, "white")
                        x = x + 120

----

The program so far
----------------------------------------

| Download: :download:`step6_star.py <files/step6_star.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step6_star.py
        :language: python
