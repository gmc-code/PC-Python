====================================================
Level 3: A rectangle function and the tree trunk
====================================================

| The tree trunk is another rectangle. So are the presents, and the snowman's hat.
| Instead of copying the rectangle code again and again, we will make our own **function** called ``rectangle``.
| At this level you will use it to draw the snow and the tree trunk.

.. image:: images/step3_rectangle.png
    :width: 300px
    :align: center
    :alt: The snowy ground with a brown tree trunk on it

----

What is a function?
----------------------------------------

| A **function** is a named block of code that you can use over and over.
| You **define** it once with ``def``. Then you **call** it (use it) whenever you need it.
| **Parameters** are the values you give the function each time, such as where to draw and what colour.

----

Define the rectangle function
----------------------------------------

.. code-block:: python

    def rectangle(x, y, width, height, colour):
        # draws a filled rectangle with its bottom-left corner at (x, y)
        t.penup()
        t.goto(x, y)
        t.setheading(0)
        t.color(colour)
        t.begin_fill()
        t.pendown()
        for i in range(2):
            t.forward(width)
            t.left(90)
            t.forward(height)
            t.left(90)
        t.end_fill()

| ``def rectangle(...)`` starts the function and gives it the name ``rectangle``.
| It has five parameters: ``x``, ``y``, ``width``, ``height`` and ``colour``.
| This is the same code as Level 2, but the numbers have been swapped for parameter names.
| All the code inside the function is **indented**.
| Defining a function doesn't draw anything. The function only runs when you **call** it.

| Put your functions near the top of the program, after the turtle set-up.

----

Call the function
----------------------------------------

.. code-block:: python

    # ---------- snowy ground ----------
    rectangle(-350, -350, 700, 170, "linen")

    # ---------- the tree ----------
    rectangle(-100, -200, 40, 45, "saddlebrown")      # trunk

| The values in the brackets are matched to the parameters **in order**:

.. list-table::
    :header-rows: 1

    * - Parameter
      - Snow
      - Trunk
    * - x
      - -350
      - -100
    * - y
      - -350
      - -200
    * - width
      - 700
      - 40
    * - height
      - 170
      - 45
    * - colour
      - "linen"
      - "saddlebrown"

| The 13 lines of the snow code from Level 2 are now just **1 line**.

----

Check your understanding
----------------------------------------

.. multichoice::

    What keyword starts a function definition?

    [x] ``def`` | Correct. ``def`` is short for define.
    [ ] ``for`` | ``for`` starts a loop.
    [ ] ``function`` | Python uses ``def``, not ``function``.
    [ ] ``import`` | ``import`` loads a library.

.. multichoice::

    In ``rectangle(-100, -200, 40, 45, "saddlebrown")``, what is the **height** of the trunk?

    [ ] 40 | 40 is the third value, which is the width.
    [x] 45 | Correct. Height is the fourth value.
    [ ] -200 | -200 is the y position.
    [ ] -100 | -100 is the x position.

.. multichoice::
    :torf:

    When Python reads ``def rectangle(...)``, it draws a rectangle straight away.

    [ ] True | Defining a function only stores it. Nothing is drawn until the function is called.
    [x] False | Correct. It draws only when you call it.

| Drag the parameter names into the function definition.

.. cloze:: python

    def rectangle(@@x@@, @@y@@, @@width@@, @@height@@, @@colour@@):
        t.penup()
        t.goto(x, y)
        t.color(colour)
        t.begin_fill()
        t.pendown()
        for i in range(2):
            t.forward(width)
            t.left(90)
            t.forward(height)
            t.left(90)
        t.end_fill()

.. fillin::

    rectangle(-100, -200, 40, 45, "saddlebrown")

    The bottom-left corner of the trunk is at x = @@-100@@, y = @@-200@@
    The trunk is @@40@@ pixels wide.
    The colour of the trunk is @@saddlebrown@@

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Make the trunk wider: 60 pixels wide instead of 40. Change x to -110 so it stays in the middle.
    2. Use ``rectangle`` to draw a yellow moon: 60 by 60 with its bottom-left corner at (200, 220).
    3. Use ``rectangle`` to draw a brown fence post: 15 wide, 80 high, standing on the snow at x = 280. (Hint: the top of the snow is at y = -180.)

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    rectangle(-110, -200, 60, 45, "saddlebrown")

            .. tab-item:: Q2

                .. code-block:: python

                    rectangle(200, 220, 60, 60, "yellow")

            .. tab-item:: Q3

                .. code-block:: python

                    rectangle(280, -180, 15, 80, "saddlebrown")

----

The program so far
----------------------------------------

| Download: :download:`step3_rectangle.py <files/step3_rectangle.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step3_rectangle.py
        :language: python
