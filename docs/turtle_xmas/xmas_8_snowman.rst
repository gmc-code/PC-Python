====================================================
Level 8: The snowman
====================================================

| The last part of the scene is a snowman.
| His body is made of three white **circles**. His face, buttons, nose and hat use the functions you have already made.

.. image:: images/step8_snowman.png
    :width: 300px
    :align: center
    :alt: The finished scene with a snowman wearing a red top hat

----

Drawing a circle
----------------------------------------

.. code-block:: python

    t.circle(50)

| ``t.circle(radius)`` draws a circle. The **radius** is the distance from the centre to the edge.
| The circle is twice as wide as the radius, so ``t.circle(50)`` is 100 pixels wide.
| The turtle draws the circle starting from the **bottom** and going anticlockwise. So the turtle's position is the bottom of the circle, not the centre.

----

The snowball function
----------------------------------------

.. code-block:: python

    def snowball(x, y, radius):
        # a white circle sitting on the point (x, y)
        t.penup()
        t.goto(x, y)
        t.setheading(0)
        t.color("white")
        t.begin_fill()
        t.pendown()
        t.circle(radius)
        t.end_fill()

| ``t.setheading(0)`` is important. If the turtle faces another way, the circle is drawn off to the side.

----

Stack the snowballs
----------------------------------------

| Each snowball sits on top of the one below. The top of a circle is at y + 2 × radius.

.. code-block:: python

    # ---------- snowman ----------
    snowball(170, -215, 50)    # body
    snowball(170, -120, 35)    # middle
    snowball(170, -55, 25)     # head

| The body starts at y = -215 and is 100 high, so its top is at -115. The middle starts a bit lower, at -120, so they overlap.

----

Face, buttons and hat
----------------------------------------

| Now reuse your functions:

.. code-block:: python

    ball(161, -22, 6, "black")     # eyes
    ball(179, -22, 6, "black")
    triangle(170, -28, 10, -12, "orange")   # carrot nose (points down)

    ball(170, -70, 7, "black")     # buttons
    ball(170, -88, 7, "black")
    ball(170, -106, 7, "black")

    rectangle(145, -7, 50, 6, "firebrick")     # hat brim
    rectangle(155, -2, 30, 32, "firebrick")    # hat top

| The nose uses a **negative height** (-12), so the triangle points down instead of up.
| The hat is two rectangles: a wide, thin brim and a taller top. It is red (``"firebrick"``) so it stands out against the dark sky. A black hat would be hard to see.

----

Check your understanding
----------------------------------------

.. multichoice::

    How wide is the circle drawn by ``t.circle(35)``?

    [ ] 35 pixels | 35 is the radius, which is only half the width.
    [x] 70 pixels | Correct. The width is 2 × radius.
    [ ] 17.5 pixels | That's half the radius.
    [ ] 350 pixels | That's 10 times too big.

.. multichoice::

    Where is the turtle compared with the circle it draws?

    [ ] At the centre | ``t.circle()`` starts from the edge, not the centre.
    [x] At the bottom of the circle | Correct, as long as it is facing right (heading 0).
    [ ] At the top of the circle | The circle is drawn upwards from the turtle.
    [ ] On the left side | It's on the left only if the turtle faces down.

.. multichoice::

    Why does the nose use a height of -12?

    [ ] It is a mistake | Python accepts negative numbers.
    [x] So the triangle points down instead of up | Correct. A negative height puts the top point below the base.
    [ ] To make the nose orange | The colour parameter does that.
    [ ] To make the nose smaller | The size comes from 10 and 12. The minus sign only changes the direction.

.. fillin::

    snowball(170, -55, 25)     # head

    The bottom of the head is at y = @@-55@@
    The radius of the head is @@25@@, so it is @@50@@ pixels wide.
    The top of the head is at y = -55 + 50 = @@-5@@

| Put the snowman code in order, from the bottom of the snowman up.

.. ordering:: python

    snowball(170, -215, 50)
    snowball(170, -120, 35)
    snowball(170, -55, 25)
    rectangle(145, -7, 50, 6, "firebrick")
    rectangle(155, -2, 30, 32, "firebrick")

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Give the snowman a red scarf: a rectangle 60 wide and 10 high at (140, -62).
    2. Give him a smile with three small black dots (size 4) below his nose.
    3. **Challenge:** give him stick arms. Use ``t.pensize(4)``, ``t.color("saddlebrown")`` and ``t.goto()`` to draw a line from (135, -90) to (90, -60), and another from (205, -90) to (250, -60).

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                | Draw the scarf **after** the snowballs so it is on top.

                .. code-block:: python

                    rectangle(140, -62, 60, 10, "red")

            .. tab-item:: Q2

                .. code-block:: python

                    ball(163, -44, 4, "black")
                    ball(170, -46, 4, "black")
                    ball(177, -44, 4, "black")

            .. tab-item:: Q3

                .. code-block:: python

                    t.pensize(4)
                    t.color("saddlebrown")

                    t.penup()
                    t.goto(135, -90)
                    t.pendown()
                    t.goto(90, -60)       # left arm

                    t.penup()
                    t.goto(205, -90)
                    t.pendown()
                    t.goto(250, -60)      # right arm

                    t.pensize(1)

----

The program so far
----------------------------------------

| This is the finished scene.
| Download: :download:`step8_snowman.py <files/step8_snowman.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step8_snowman.py
        :language: python
