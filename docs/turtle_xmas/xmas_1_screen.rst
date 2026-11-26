====================================================
Level 1: Set up the screen and turtle
====================================================

| Every turtle program needs a **screen** to draw on and a **turtle** to do the drawing.
| At this level you will make a dark blue night sky.

.. image:: images/step1_screen.png
    :width: 300px
    :align: center
    :alt: An empty dark blue window

----

Import the turtle library
----------------------------------------

| The first line loads Python's turtle library so we can use it.

.. code-block:: python

    import turtle

----

Set up the screen
----------------------------------------

.. code-block:: python

    screen = turtle.Screen()
    screen.setup(700, 700)            # window size in pixels
    screen.title("Christmas Scene")
    screen.bgcolor("midnightblue")

| ``screen = turtle.Screen()`` makes the window and gives it the name ``screen``.
| ``screen.setup(700, 700)`` makes the window 700 pixels wide and 700 pixels high.
| ``screen.title("Christmas Scene")`` puts words in the window's title bar.
| ``screen.bgcolor("midnightblue")`` sets the background colour. Python spells it ``color`` in code.

----

Set up the turtle
----------------------------------------

.. code-block:: python

    t = turtle.Turtle()
    t.speed(0)                        # 0 = fastest
    t.hideturtle()

| ``t = turtle.Turtle()`` makes a turtle and gives it the short name ``t``.
| Every drawing command starts with ``t.``, for example ``t.forward(100)``.
| ``t.speed(0)`` makes the turtle draw as fast as possible. Speeds go from 1 (slow) to 10 (fast), and 0 is fastest of all.
| ``t.hideturtle()`` hides the turtle arrow so only the drawing shows.

----

Keep the window open
----------------------------------------

.. code-block:: python

    turtle.done()

| ``turtle.done()`` always goes on the **last line**. It keeps the window open until you close it.

----

Check your understanding
----------------------------------------

.. multichoice::

    What does ``screen.bgcolor("midnightblue")`` do?

    [ ] Changes the colour of the lines the turtle draws | That's ``t.color()``.
    [x] Changes the background colour of the window | Correct.
    [ ] Changes the title of the window | That's ``screen.title()``.
    [ ] Makes the window bigger | That's ``screen.setup()``.

.. multichoice::

    Why do we use ``t.hideturtle()``?

    [ ] To delete the turtle | The turtle still exists and can still draw.
    [x] So only the drawing shows, not the turtle arrow | Correct.
    [ ] To stop the turtle drawing | ``t.penup()`` stops drawing lines.
    [ ] To make the turtle draw faster | ``t.speed(0)`` does that.

.. multichoice::
    :torf:

    ``turtle.done()`` should be the first line of the program.

    [ ] True | It must be the last line. Any code after it will not run until the window is closed.
    [x] False | Correct. It goes on the last line.

| Put the lines of the program in the right order.

.. ordering:: python
    :fixed: 2

    import turtle

    screen = turtle.Screen()
    screen.setup(700, 700)
    screen.bgcolor("midnightblue")
    t = turtle.Turtle()
    t.hideturtle()
    turtle.done()

.. gapfill::
    :instructions: Choose the right word for each gap:

    screen = turtle.@@Screen|Turtle|Window@@()
    screen.@@bgcolor|colour|background@@("midnightblue")
    t = turtle.@@Turtle|Screen|Pen@@()
    t.@@speed|fast|go@@(0)

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Change the background colour to ``"darkslateblue"``.
    2. Change the window title to your own name, for example ``"Sam's Christmas Scene"``.
    3. Make the window 600 pixels wide and 500 pixels high.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    screen.bgcolor("darkslateblue")

            .. tab-item:: Q2

                .. code-block:: python

                    screen.title("Sam's Christmas Scene")

            .. tab-item:: Q3

                .. code-block:: python

                    screen.setup(600, 500)

| Some colours to try: ``"black"``, ``"navy"``, ``"darkslateblue"``, ``"skyblue"``, ``"lavender"``.

----

The program so far
----------------------------------------

| Download: :download:`step1_screen.py <files/step1_screen.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step1_screen.py
        :language: python
