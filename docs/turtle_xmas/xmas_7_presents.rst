====================================================
Level 7: Presents under the tree
====================================================

| At this level you will put wrapped presents under the tree.
| A present is made of shapes you can already draw: rectangles for the box and ribbon, and dots for the bow.
| So the ``present`` function will **call your other functions**.

.. image:: images/step7_presents.png
    :width: 300px
    :align: center
    :alt: The tree with three wrapped presents underneath

----

The parts of a present
----------------------------------------

* the box: a square ``rectangle``
* a ribbon going up and down: a thin, tall ``rectangle`` in the middle
* a ribbon going across: a thin, wide ``rectangle`` in the middle
* a bow on top: two small ``ball`` dots

----

The present function
----------------------------------------

.. code-block:: python

    def present(x, y, size, box_colour, ribbon_colour):
        # a square box with a ribbon cross and a bow on top
        rectangle(x, y, size, size, box_colour)
        rectangle(x + size / 2 - 4, y, 8, size, ribbon_colour)
        rectangle(x, y + size / 2 - 4, size, 8, ribbon_colour)
        ball(x + size / 2 - 7, y + size + 4, 12, ribbon_colour)
        ball(x + size / 2 + 7, y + size + 4, 12, ribbon_colour)

.. image:: images/present_function_diagram.png
    :width: 750px
    :align: center
    :alt: A present labelled with numbers 1 to 5 matching the five lines of the present function: the box, the ribbon going up, the ribbon going across and the two bow dots, with their positions worked out from x, y and size

| Line by line:

* ``rectangle(x, y, size, size, box_colour)``: the box is a square, so the width and height are both ``size``.
* ``rectangle(x + size / 2 - 4, y, 8, size, ribbon_colour)``: an 8-pixel-wide ribbon. ``size / 2`` finds the middle of the box, and ``- 4`` moves left by half the ribbon's width so it is centred.
* ``rectangle(x, y + size / 2 - 4, size, 8, ribbon_colour)``: the same idea, but going across.
* The two ``ball`` lines put a dot either side of the middle, just above the top of the box (``y + size + 4``).

| The ``present`` function must come **after** ``rectangle`` and ``ball`` in your program, because it uses them.

----

Put the presents under the tree
----------------------------------------

.. code-block:: python

    # ---------- presents under the tree ----------
    present(-230, -215, 50, "red", "gold")
    present(-50, -215, 45, "royalblue", "white")
    present(5, -215, 35, "purple", "lime")

| One line of code now draws 5 shapes. That's the power of functions!

----

Check your understanding
----------------------------------------

.. multichoice::

    How many shapes does one call of ``present(...)`` draw?

    [ ] 1 | It calls other functions to draw several shapes.
    [ ] 3 | Count the rectangles **and** the balls.
    [x] 5 | Correct: 3 rectangles and 2 balls.
    [ ] 8 | There are 5 function calls inside ``present``.

.. multichoice::

    In ``present(-50, -215, 45, "royalblue", "white")``, what colour is the ribbon?

    [ ] royalblue | That's ``box_colour``, the 4th value.
    [x] white | Correct. ``ribbon_colour`` is the 5th value.
    [ ] It depends on the box | Each colour is set separately.
    [ ] gold | That's the ribbon on the first present.

.. multichoice::

    Why is the ribbon at ``x + size / 2 - 4`` and not ``x + size / 2``?

    [x] The ribbon is 8 wide, so moving left 4 centres it on the middle of the box | Correct.
    [ ] To leave a gap between the ribbon and the box | The ribbon sits on top of the box.
    [ ] Because the box starts at -4 | The box starts at x.
    [ ] To make the ribbon thinner | The width (8) sets the thickness.

.. gapfill::
    :instructions: Choose the right value for each gap:

    def present(x, y, size, box_colour, ribbon_colour):
        rectangle(x, y, @@size|8|x@@, size, box_colour)
        rectangle(x + size / 2 - 4, y, @@8|size|4@@, size, ribbon_colour)
        rectangle(x, y + size / 2 - 4, size, 8, @@ribbon_colour|box_colour|colour@@)
        ball(x + size / 2 - 7, y + size + 4, 12, ribbon_colour)
        ball(x + size / 2 + 7, y + size + 4, 12, ribbon_colour)

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Add a fourth present: a green box with a red ribbon, size 40, at (-170, -215).
    2. Make a big present on the right side of the snow, size 70, at (240, -230).
    3. **Challenge:** stack a small present (size 25) on top of the red present. (Hint: the red box is 50 high and starts at y = -215.)

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    present(-170, -215, 40, "green", "red")

            .. tab-item:: Q2

                | Answers will vary for the colours. For example:

                .. code-block:: python

                    present(240, -230, 70, "orange", "white")

            .. tab-item:: Q3

                | The top of the red box is at -215 + 50 = -165. Start the small box a bit higher so it sits above the bow, and move it right so it is centred: -230 + 12 = -218.

                .. code-block:: python

                    present(-218, -155, 25, "deepskyblue", "white")

----

The program so far
----------------------------------------

| Download: :download:`step7_presents.py <files/step7_presents.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/step7_presents.py
        :language: python
