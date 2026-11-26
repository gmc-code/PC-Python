====================================================
Level 4: Triangles for the tree
====================================================

| A Christmas tree is made of three green triangles stacked on top of each other.
| At this level you will make a ``triangle`` function and draw the tree.

.. image:: images/step4_tree.png
    :width: 300px
    :align: center
    :alt: A green tree made of three triangles on a brown trunk

----

Drawing by joining points
----------------------------------------

| Our tree triangles are tall and thin, not equal-sided. The easiest way to draw them is to **join three points** with ``t.goto()``.
| If the pen is down, ``t.goto()`` draws a straight line from where the turtle is to the new point.

.. code-block:: python

    t.penup()
    t.goto(-210, -160)    # bottom-left corner
    t.pendown()
    t.goto(50, -160)      # bottom-right corner
    t.goto(-80, -50)      # top point
    t.goto(-210, -160)    # back to the start

| The last ``goto`` goes back to where it started, which closes the shape so it can be filled.

----

The triangle function
----------------------------------------

| Our function uses the **bottom-middle** point (x, y), the **width** and the **height**:

* bottom-left corner: half the width to the left, ``(x - width / 2, y)``
* bottom-right corner: half the width to the right, ``(x + width / 2, y)``
* top point: straight up by the height, ``(x, y + height)``

.. image:: images/triangle_function_diagram.png
    :width: 550px
    :align: center
    :alt: A triangle showing the bottom-middle point (x, y), the three corners worked out from the width and height, and the order the turtle visits them

| The orange arrows show the three ``t.goto()`` lines that draw the sides, in order.

.. code-block:: python

    def triangle(x, y, width, height, colour):
        # draws a filled triangle with its bottom-middle at (x, y)
        t.penup()
        t.goto(x - width / 2, y)
        t.color(colour)
        t.begin_fill()
        t.pendown()
        t.goto(x + width / 2, y)
        t.goto(x, y + height)
        t.goto(x - width / 2, y)
        t.end_fill()

| In Python, ``/`` means divide. ``width / 2`` is half the width.

----

Draw the tree
----------------------------------------

| Add these three lines straight after the trunk:

.. code-block:: python

    triangle(-80, -160, 260, 110, "darkgreen")        # bottom layer
    triangle(-80, -90, 210, 100, "forestgreen")       # middle layer
    triangle(-80, -20, 160, 110, "green")             # top layer

| All three layers have x = -80, so they line up in the middle of the trunk.
| Each layer is a bit narrower and starts a bit higher, so the layers overlap.
| The order matters: shapes drawn later are drawn **on top** of earlier ones.

----

Check your understanding
----------------------------------------

.. multichoice::

    What does ``t.goto(x, y + height)`` find?

    [ ] The bottom-left corner | That's ``(x - width / 2, y)``.
    [ ] The bottom-right corner | That's ``(x + width / 2, y)``.
    [x] The top point of the triangle | Correct. It goes straight up from the bottom-middle by the height.
    [ ] The middle of the triangle | The top is a full height above the base, not halfway.

.. multichoice::

    Why do all three tree layers use x = -80?

    [x] So the layers are lined up above the middle of the trunk | Correct. The trunk is 40 wide starting at -100, so its middle is -80.
    [ ] Because triangles must always use -80 | You can use any x value.
    [ ] To make each layer narrower | The width parameter changes that.
    [ ] To make the layers overlap | Different y values make them overlap.

.. multichoice::

    The bottom layer is ``triangle(-80, -160, 260, 110, "darkgreen")``. What is the x value of its **bottom-left** corner?

    [ ] -80 | That's the middle of the base.
    [x] -210 | Correct. -80 - 260 / 2 = -80 - 130 = -210
    [ ] 50 | That's the bottom-right corner: -80 + 130.
    [ ] -340 | Only half the width goes to the left.

| Put the lines of the function in order.

.. ordering:: python
    :fixed: 1

    def triangle(x, y, width, height, colour):
        t.penup()
        t.goto(x - width / 2, y)
        t.color(colour)
        t.begin_fill()
        t.pendown()
        t.goto(x + width / 2, y)
        t.goto(x, y + height)
        t.goto(x - width / 2, y)
        t.end_fill()

.. fillin::

    triangle(-80, -20, 160, 110, "green")       # top layer

    The bottom-middle of the top layer is at y = @@-20@@
    Half of the width is @@80@@
    The bottom-right corner is at x = -80 + 80 = @@0@@
    The top point is at y = -20 + 110 = @@90@@

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Change the colours of the three layers to three shades you like, for example ``"seagreen"``, ``"mediumseagreen"`` and ``"limegreen"``.
    2. Add a small fourth layer on top: 110 wide and 80 high, with its bottom-middle at (-80, 40).
    3. Draw a white snowy mountain in the background on the right: a triangle with its bottom-middle at (220, -180), 300 wide and 250 high. Draw it **before** the tree so the tree is in front.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    triangle(-80, -160, 260, 110, "seagreen")
                    triangle(-80, -90, 210, 100, "mediumseagreen")
                    triangle(-80, -20, 160, 110, "limegreen")

            .. tab-item:: Q2

                .. code-block:: python

                    triangle(-80, 40, 110, 80, "green")

            .. tab-item:: Q3

                | Put this line after the snow but before the trunk:

                .. code-block:: python

                    triangle(220, -180, 300, 250, "white")

----

The program so far
----------------------------------------

| Download: :download:`step4_tree.py <files/step4_tree.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step4_tree.py
        :language: python
