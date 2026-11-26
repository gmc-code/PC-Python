====================================================
Level 7: A new scene every time you press Space
====================================================

| Running the program again to see a new scene gets a bit slow.
| At this level you will put the whole scene into one function, ``draw_scene()``, and make it run again whenever you press the **Space** bar.

.. image:: images/ext7_new_scene.png
    :width: 300px
    :align: center
    :alt: One of the random scenes drawn when Space is pressed

----

Put the scene in a function
----------------------------------------

| Move all the drawing code (from the snowy ground down to ``screen.update()``) into a function. Indent every line by one Tab so it is inside the function.

.. code-block:: python

    def draw_scene():
        # draws a new random scene
        t.clear()                     # rub out the old scene

        # ---------- snowy ground ----------
        rectangle(-350, -350, 700, 170, "linen")

        # ... snowflakes, trees, snowmen and presents, all indented ...

        screen.update()               # show everything that was drawn

| ``t.clear()`` rubs out everything the turtle has drawn, so each new scene starts on a clean screen. The background colour stays, because that belongs to the screen, not the turtle.

----

Listen for the Space bar
----------------------------------------

| At the bottom of the program, before ``turtle.done()``:

.. code-block:: python

    # ---------- start ----------
    draw_scene()                      # draw the first scene
    screen.onkey(draw_scene, "space") # press Space to draw a new scene
    screen.listen()                   # listen for key presses

    turtle.done()

| ``draw_scene()`` draws the first scene straight away.
| ``screen.onkey(draw_scene, "space")`` tells the screen: "when the Space key is pressed, run ``draw_scene``".
| Notice there are **no brackets** after ``draw_scene`` in ``onkey``. We are telling the screen **which** function to run later, not running it now.
| ``screen.listen()`` makes the window listen for key presses. You may need to click on the window first so it has the focus.

----

Check your understanding
----------------------------------------

.. multichoice::

    What does ``t.clear()`` do at the start of ``draw_scene``?

    [x] Rubs out the old scene so the new one is drawn on a clean screen | Correct.
    [ ] Changes the background to white | The background colour stays the same.
    [ ] Closes the window | ``t.clear()`` only rubs out drawings.
    [ ] Picks new random numbers | The ``random`` calls do that.

.. multichoice::

    Why is it ``screen.onkey(draw_scene, "space")`` and not ``screen.onkey(draw_scene(), "space")``?

    [x] Without brackets we give onkey the function to run later; with brackets it would run straight away | Correct.
    [ ] Brackets are not allowed in Python | Brackets are used all the time.
    [ ] It makes the scene draw faster | Speed is not the reason.
    [ ] ``draw_scene`` has no code inside it | It has all the drawing code.

.. multichoice::

    You press Space but nothing happens. Which line might be missing?

    [ ] ``import random`` | That would give an error when the program starts.
    [x] ``screen.listen()`` | Correct. Without it, the window doesn't listen for keys. Also check you have clicked on the window.
    [ ] ``t.hideturtle()`` | That only hides the turtle.
    [ ] ``screen.title("Christmas Scene")`` | The title doesn't affect key presses.

| Put the start-up lines in order.

.. ordering:: python

    draw_scene()
    screen.onkey(draw_scene, "space")
    screen.listen()
    turtle.done()

----

Challenges
----------------------------------------

.. admonition:: Challenges

    1. Also draw a new scene when the **n** key is pressed.
    2. Give each scene a random sky colour from ``"midnightblue"``, ``"navy"``, ``"darkslateblue"`` and ``"black"``.
    3. Write ``"Merry Christmas!"`` across the top of each scene in a random colour.
    4. Press **q** to close the window. (Hint: ``screen.bye`` closes the window.)

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: 1

                .. code-block:: python

                    screen.onkey(draw_scene, "n")

            .. tab-item:: 2

                | Add this line inside ``draw_scene``, just after ``t.clear()``:

                .. code-block:: python

                    screen.bgcolor(random.choice(["midnightblue", "navy", "darkslateblue", "black"]))

            .. tab-item:: 3

                | Add these lines inside ``draw_scene``, just before ``screen.update()``:

                .. code-block:: python

                    t.penup()
                    t.goto(0, 290)
                    t.color(random.choice(["gold", "white", "red", "lime"]))
                    t.write("Merry Christmas!", align="center", font=("Arial", 28, "bold"))

            .. tab-item:: 4

                .. code-block:: python

                    screen.onkey(screen.bye, "q")

----

The finished program
----------------------------------------

| Download: :download:`ext7_new_scene.py <files/ext7_new_scene.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/ext7_new_scene.py
        :language: python
