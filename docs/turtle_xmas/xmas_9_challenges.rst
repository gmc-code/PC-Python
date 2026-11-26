====================================================
Level 9: Make it your own
====================================================

| You have built the whole Christmas scene. Now use your skills to make your own version.
| Start from the finished program: :download:`christmas.py <files/christmas.py>`

----

Your functions
----------------------------------------

| Here are all the functions you made. Each one draws a shape with one line of code.

.. list-table::
    :header-rows: 1
    :widths: 45 55

    * - Function call
      - What it draws
    * - ``rectangle(x, y, width, height, colour)``
      - A filled rectangle; (x, y) is the bottom-left corner
    * - ``triangle(x, y, width, height, colour)``
      - A filled triangle; (x, y) is the middle of the base
    * - ``ball(x, y, size, colour)``
      - A dot centred on (x, y)
    * - ``star(x, y, side, colour)``
      - A 5-pointed star; (x, y) is its top point and ``side`` is the length of each short side
    * - ``present(x, y, size, box_colour, ribbon_colour)``
      - A wrapped box with a ribbon and bow
    * - ``snowball(x, y, radius)``
      - A white circle sitting on (x, y)

----

Review quiz
----------------------------------------

.. mcqgroup::

    .. multichoice::

        Which line sets up the turtle so it can draw?

        [ ] ``screen = turtle.Screen()`` | That makes the window.
        [x] ``t = turtle.Turtle()`` | Correct.
        [ ] ``import turtle`` | That loads the library.
        [ ] ``turtle.done()`` | That keeps the window open at the end.

    .. multichoice::

        Which two commands go either side of a shape to colour it in?

        [x] ``t.begin_fill()`` and ``t.end_fill()`` | Correct.
        [ ] ``t.penup()`` and ``t.pendown()`` | They control whether lines are drawn.
        [ ] ``t.color()`` and ``t.dot()`` | ``t.color()`` picks the colour but doesn't fill.
        [ ] ``t.start()`` and ``t.stop()`` | These aren't turtle commands.

    .. multichoice::

        What is a **parameter**?

        [ ] A loop that repeats code | That's a ``for`` loop.
        [x] A value you give a function, such as x, y or colour | Correct.
        [ ] A type of shape | Shapes are drawn by functions.
        [ ] The name of the turtle | The turtle's name is ``t``.

    .. multichoice::

        Which point is on the **left** side of the screen, **above** the middle?

        [ ] (200, 150) | Positive x is on the right.
        [x] (-200, 150) | Correct. Negative x is left, positive y is up.
        [ ] (-200, -150) | Negative y is below the middle.
        [ ] (200, -150) | That's right and below.

    .. multichoice::

        How many degrees does the turtle turn at each point of a 5-pointed star?

        [ ] 72 | That is the turn at each inner corner.
        [ ] 90 | That makes a square.
        [x] 144 | Correct. Each point is a sharp right turn of 144 degrees.
        [ ] 180 | That turns the turtle right around.

    .. multichoice::

        ``t.circle(40)`` draws a circle that is how wide?

        [ ] 40 pixels | 40 is the radius.
        [x] 80 pixels | Correct. Width = 2 × radius.
        [ ] 20 pixels | That's half the radius.
        [ ] 400 pixels | That's 10 times too big.

    .. multichoice::

        Shape A is drawn first and shape B is drawn second, in the same place. What do you see?

        [ ] Shape A on top | Earlier shapes get covered.
        [x] Shape B on top | Correct. Shapes drawn later go on top.
        [ ] Neither shape | Both are drawn.
        [ ] A mix of both colours | The later shape covers the earlier one.

----

Word search
----------------------------------------

.. wordsearch:: Turtle words
    :size: 12
    :directions: easy
    :clues:

    TURTLE     : The library we import to draw
    SCREEN     : The window we draw on
    PENUP      : Lift the pen so the turtle moves without drawing
    GOTO       : Jump to a point (x, y)
    FILL       : Colour in a shape
    LOOP       : Code that repeats
    FUNCTION   : A named block of code you can reuse
    PARAMETER  : A value you give a function
    RADIUS     : Centre to edge of a circle
    DOT        : A filled round spot
    HEADING    : The direction the turtle faces

----

Design challenges
----------------------------------------

| Choose at least **three** challenges. Plan positions using the coordinate grid on the :doc:`introduction page <xmas_introduction>`.

.. admonition:: Challenges

    1. **Snowy night:** use a ``for`` loop to scatter at least 10 snowflakes (small white dots) across the sky.
    2. **Second tree:** draw a smaller tree on the right side of the screen, with its own star and balls.
    3. **Moon:** draw a yellow moon in the top corner using ``t.dot()``. Then draw a midnight-blue dot slightly overlapping it to make a crescent.
    4. **Snow family:** add a small snow child next to the snowman.
    5. **House:** draw a house with a door and windows using ``rectangle`` and a ``triangle`` roof.
    6. **Message:** write a greeting in the sky with ``t.write("Merry Christmas!", font=("Arial", 24, "bold"))``.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: 1

                | Each time round the loop, x and y change, so the snowflakes are spread out.

                .. code-block:: python

                    x = -320
                    y = 300
                    for i in range(12):
                        ball(x, y, 6, "white")
                        x = x + 55
                        if y == 300:
                            y = 250
                        else:
                            y = 300

            .. tab-item:: 2

                .. code-block:: python

                    rectangle(255, -200, 20, 25, "saddlebrown")
                    triangle(265, -175, 120, 70, "darkgreen")
                    triangle(265, -130, 90, 70, "green")
                    star(265, -39, 11, "gold")
                    ball(240, -155, 10, "red")
                    ball(285, -140, 10, "gold")

            .. tab-item:: 3

                .. code-block:: python

                    ball(260, 260, 80, "yellow")
                    ball(285, 275, 80, "midnightblue")

            .. tab-item:: 4

                .. code-block:: python

                    snowball(260, -215, 30)
                    snowball(260, -160, 20)
                    ball(254, -137, 4, "black")
                    ball(266, -137, 4, "black")

            .. tab-item:: 5

                .. code-block:: python

                    rectangle(230, -180, 100, 80, "firebrick")      # walls
                    triangle(280, -100, 130, 55, "darkred")          # roof
                    rectangle(268, -180, 24, 45, "saddlebrown")     # door
                    rectangle(238, -140, 22, 22, "gold")            # window
                    rectangle(300, -140, 22, 22, "gold")            # window

            .. tab-item:: 6

                .. code-block:: python

                    t.penup()
                    t.goto(0, 250)
                    t.color("white")
                    t.write("Merry Christmas!", align="center", font=("Arial", 24, "bold"))
