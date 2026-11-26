====================================================
Christmas scene: introduction
====================================================

| In this tutorial you will use Python turtle to draw a Christmas scene.
| You will build it one step at a time. Each level adds one new part of the picture and one new coding skill.

.. image:: images/step8_snowman.png
    :width: 350px
    :align: center
    :alt: The finished Christmas scene: a decorated tree with a star, presents and a snowman

----

The levels
----------------------------------------

.. list-table::
    :header-rows: 1
    :widths: 10 30 60

    * - Level
      - What you draw
      - New skill
    * - 1
      - The night sky
      - Setting up the screen and the turtle
    * - 2
      - The snowy ground
      - Moving with ``goto``, filling shapes with colour, a ``for`` loop
    * - 3
      - The tree trunk
      - Making your own **function** with **parameters**
    * - 4
      - The tree
      - Drawing triangles by joining points
    * - 5
      - Christmas balls
      - Drawing dots
    * - 6
      - The star
      - Turning angles and repeating
    * - 7
      - Presents
      - A function that uses other functions
    * - 8
      - The snowman
      - Drawing circles
    * - 9
      - Your own scene
      - Using all your skills

| At each level you will:

* read how the new code works
* answer some quick questions to check you understand
* do practice tasks to try the skill yourself (answers are hidden in a dropdown)

----

The coordinate grid
----------------------------------------

| The turtle screen is a grid. The centre of the screen is the point **(0, 0)**.
| **x** goes left (negative) and right (positive). **y** goes down (negative) and up (positive).
| Our screen is 700 pixels wide and 700 pixels high, so x and y both go from -350 to 350.
| Use this picture to work out where to draw things.

.. image:: images/coordinate_grid.png
    :width: 500px
    :align: center
    :alt: The Christmas scene drawn on top of a coordinate grid with lines every 50 pixels

.. multichoice::

    Look at the grid. Roughly where is the **top of the snowman's hat**?

    [ ] (170, -215) | That's where the bottom of the snowman sits on the snow.
    [x] (170, 30) | Correct. The hat is at x = 170 and its top is just above the x axis.
    [ ] (-80, 105) | That's the star at the top of the tree.
    [ ] (30, 170) | x and y are swapped. x always comes first.

.. multichoice::

    Which point is the **centre** of the screen?

    [x] (0, 0) | Correct. The centre is where the x axis and y axis cross.
    [ ] (350, 350) | That's the top-right corner.
    [ ] (-350, -350) | That's the bottom-left corner.
    [ ] (700, 700) | The screen only goes up to 350 in each direction.

----

Getting the code
----------------------------------------

| Each level has the full program so far, ready to download.
| The finished program is here: :download:`christmas.py <files/christmas.py>`

.. admonition:: Tip

    | Never save your own file as ``turtle.py``.
    | Python would load your file instead of the real turtle library, and nothing would work.
