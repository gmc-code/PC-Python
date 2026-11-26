====================================================
Level 5: A random scene
====================================================

| Now let Python decide **how many** trees, snowmen, presents and snowflakes to draw, as well as where they go and how big they are.
| To stop things landing in silly places (a snowman in the sky, or a tree half off the screen), each kind of thing gets its own **area**.

.. image:: images/ext5_scene.png
    :width: 300px
    :alt: A random scene with two trees, two snowmen, presents and snowflakes

.. image:: images/ext5_scene_b.png
    :width: 300px
    :alt: Another random scene from the same program

----

Drawing everything at once: tracer
----------------------------------------

| A scene can now have hundreds of shapes, and even at ``t.speed(0)`` the turtle takes a while to draw them all.
| Add this line to the screen set-up:

.. code-block:: python

    screen.tracer(0)                  # draw everything at once (see screen.update())

| ``screen.tracer(0)`` turns off the animation, so nothing appears while the turtle is drawing.
| Then, at the very end of the drawing (just before ``turtle.done()``), add:

.. code-block:: python

    screen.update()                   # show everything that was drawn

| ``screen.update()`` shows the whole finished picture in one go. If you forget it, you might see a blank or half-drawn screen.

----

Areas
----------------------------------------

| An **area** is a box on the screen. Each thing's (x, y) point must land inside its area.

.. code-block:: python

    # ---------- areas: where each kind of thing can go ----------
    # each area is the box its (x, y) point must land in
    TREE_LEFT, TREE_RIGHT, TREE_BOTTOM, TREE_TOP = -280, -40, -200, -175
    SNOWMAN_LEFT, SNOWMAN_RIGHT, SNOWMAN_BOTTOM, SNOWMAN_TOP = 60, 290, -235, -195
    PRESENT_LEFT, PRESENT_RIGHT, PRESENT_BOTTOM, PRESENT_TOP = -330, 270, -330, -255

| Each line gives four variables their values in one go, in order. For example, ``TREE_LEFT`` is -280 and ``TREE_TOP`` is -175.

.. image:: images/ext5_areas.png
    :width: 450px
    :align: center
    :alt: A random scene with the tree area outlined in red, the snowman area in blue and the present area in orange

* The **tree area** is a thin strip just below the top of the snow (y = -180), so trees stand on the snow. It stops at x = -40 so trees stay on the left.
* The **snowman area** is on the right.
* The **present area** is along the front of the snow.

| The areas are a little narrower than the screen. The (x, y) point is the **middle** of a tree or snowman, so if it were right at the edge, half the tree would be off the screen.
| For presents, (x, y) is the **bottom-left corner**, so a present can stick out past the right side of its area. That's why the present area stops at x = 270.

----

A random number of things
----------------------------------------

| A ``for`` loop with a random number in ``range()`` draws a random number of things:

.. code-block:: python

    # ---------- trees ----------
    for i in range(random.randint(2, 4)):
        x = random.randint(TREE_LEFT, TREE_RIGHT)
        y = random.randint(TREE_BOTTOM, TREE_TOP)
        s = random.randint(4, 8) / 10
        tree(x, y, s)

| ``range(random.randint(2, 4))`` means the loop runs 2, 3 or 4 times.
| Each time round the loop, a new x, y and scale are picked, so every tree is different.

| The snowmen and presents work the same way:

.. code-block:: python

    # ---------- snowmen ----------
    for i in range(random.randint(1, 3)):
        x = random.randint(SNOWMAN_LEFT, SNOWMAN_RIGHT)
        y = random.randint(SNOWMAN_BOTTOM, SNOWMAN_TOP)
        s = random.randint(5, 9) / 10
        snowman(x, y, s)

    # ---------- presents ----------
    for i in range(random.randint(3, 8)):
        x = random.randint(PRESENT_LEFT, PRESENT_RIGHT)
        y = random.randint(PRESENT_BOTTOM, PRESENT_TOP)
        size = random.randint(25, 50)
        present(x, y, size, random.choice(BOX_COLOURS), random.choice(RIBBON_COLOURS))

| And snowflakes can go anywhere in the sky (above y = -170):

.. code-block:: python

    # ---------- snowflakes in the sky ----------
    for i in range(random.randint(40, 80)):
        x = random.randint(-345, 345)
        y = random.randint(-170, 345)
        ball(x, y, random.randint(3, 7), "white")

| Draw the snowflakes **first**, straight after the snow, so the trees and snowmen are drawn in front of them.

----

Check your understanding
----------------------------------------

.. multichoice::

    Why do we use ``screen.tracer(0)``?

    [x] So the whole scene appears at once instead of being slowly drawn | Correct.
    [ ] To make the snowflakes white | ``ball(..., "white")`` does that.
    [ ] To turn off the random numbers | It has nothing to do with ``random``.
    [ ] To clear the screen | ``t.clear()`` clears what the turtle drew.

.. multichoice::

    You run the program and the screen stays blank. What have you most likely forgotten?

    [ ] ``import random`` | That would give an error message, not a blank screen.
    [x] ``screen.update()`` at the end | Correct. With tracer off, nothing shows until you update the screen.
    [ ] ``t.hideturtle()`` | That only hides the turtle arrow.
    [ ] The colour lists | That would give an error message.

.. multichoice::

    How many times can ``for i in range(random.randint(1, 3)):`` run?

    [ ] Exactly 3 times | The number is picked at random.
    [x] 1, 2 or 3 times | Correct.
    [ ] 0, 1, 2 or 3 times | ``randint(1, 3)`` never picks 0.
    [ ] Any number of times | Only 1, 2 or 3.

.. fillin::

    TREE_LEFT, TREE_RIGHT, TREE_BOTTOM, TREE_TOP = -280, -40, -200, -175

    A tree's x can be anything from @@-280@@ to @@-40@@
    A tree's y can be anything from @@-200@@ to @@-175@@

| Put the lines in order to draw a random number of snowmen. Click a line to change its indent.

.. ordering:: python
    :show-code:

    for i in range(random.randint(1, 3)):
        x = random.randint(SNOWMAN_LEFT, SNOWMAN_RIGHT)
        y = random.randint(SNOWMAN_BOTTOM, SNOWMAN_TOP)
        s = random.randint(5, 9) / 10
        snowman(x, y, s)
    screen.update()

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Make it a blizzard: draw 150 to 250 snowflakes.
    2. Add a yellow moon (a dot 70 wide) at a random place in the top-right of the sky: x from 150 to 300, y from 220 to 300. Draw it before the snowflakes.
    3. **Challenge:** write a function ``outline(left, right, bottom, top, colour)`` that draws the outline of an area, and use it to show all three areas while you test your program.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    for i in range(random.randint(150, 250)):

            .. tab-item:: Q2

                .. code-block:: python

                    ball(random.randint(150, 300), random.randint(220, 300), 70, "yellow")

            .. tab-item:: Q3

                .. code-block:: python

                    def outline(left, right, bottom, top, colour):
                        # draws the outline of an area (for testing)
                        t.penup()
                        t.goto(left, bottom)
                        t.color(colour)
                        t.pensize(3)
                        t.pendown()
                        t.goto(right, bottom)
                        t.goto(right, top)
                        t.goto(left, top)
                        t.goto(left, bottom)
                        t.pensize(1)

                    outline(TREE_LEFT, TREE_RIGHT, TREE_BOTTOM, TREE_TOP, "red")
                    outline(SNOWMAN_LEFT, SNOWMAN_RIGHT, SNOWMAN_BOTTOM, SNOWMAN_TOP, "blue")
                    outline(PRESENT_LEFT, PRESENT_RIGHT, PRESENT_BOTTOM, PRESENT_TOP, "darkorange")

                | Put the ``outline`` calls just before ``screen.update()``.

----

The program so far
----------------------------------------

| Download: :download:`ext5_scene.py <files/ext5_scene.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/ext5_scene.py
        :language: python
