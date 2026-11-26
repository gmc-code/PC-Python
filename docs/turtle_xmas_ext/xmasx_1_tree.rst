====================================================
Level 1: A tree function
====================================================

| In the first tutorial the tree was drawn with 15 lines of code, all with fixed numbers. It could only ever be drawn in one place, at one size.
| At this level you will put all those lines into one function, ``tree(x, y, s)``, that can draw a tree **anywhere** and at **any size**.

.. image:: images/ext1_tree_sizes.png
    :width: 450px
    :align: center
    :alt: Three trees drawn by the tree function at scale 1, 0.6 and 0.3, each with a red dot at the bottom-middle of its trunk

----

Step 1: measure from one point
----------------------------------------

| A function needs one point to draw everything from. For the tree we use the **bottom-middle of the trunk**. We call it (x, y).
| In the first tutorial that point was (-80, -200).
| Every other part is then described as **how far it is from (x, y)**. To find that, take away -80 from each x and -200 from each y.

.. list-table::
    :header-rows: 1

    * - Part
      - Old code
      - How far from (-80, -200)
      - New code
    * - Trunk
      - ``rectangle(-100, -200, ...)``
      - 20 left, 0 up
      - ``rectangle(x - 20, y, ...)``
    * - Bottom layer
      - ``triangle(-80, -160, ...)``
      - 0 across, 40 up
      - ``triangle(x, y + 40, ...)``
    * - Star
      - ``star(-80, 123, ...)``
      - 0 across, 323 up
      - ``star(x, y + 323, ...)``
    * - First ball
      - ``ball(-150, -140, ...)``
      - 70 left, 60 up
      - ``ball(x - 70, y + 60, ...)``

| Now if you change x and y, **every** part moves together.

----

Step 2: scale by multiplying
----------------------------------------

| To make the tree bigger or smaller, multiply **every** measurement by a scale number ``s``:

* ``s = 1`` draws the tree at full size
* ``s = 0.5`` draws it at half size (every measurement is halved)
* ``s = 2`` would draw it twice as big

| Distances from (x, y) are scaled too. Otherwise a small tree would have its star floating far above it.

----

The tree function
----------------------------------------

.. code-block:: python

    def tree(x, y, s):
        # a decorated Christmas tree; (x, y) is the bottom-middle of the trunk
        # s is the scale: 1 = full size, 0.5 = half size
        rectangle(x - 20 * s, y, 40 * s, 45 * s, "saddlebrown")      # trunk
        triangle(x, y + 40 * s, 260 * s, 110 * s, "darkgreen")       # bottom layer
        triangle(x, y + 110 * s, 210 * s, 100 * s, "forestgreen")    # middle layer
        triangle(x, y + 180 * s, 160 * s, 110 * s, "green")          # top layer
        star(x, y + 323 * s, 19 * s, "gold")                         # star on top
        ball(x - 70 * s, y + 60 * s, 18 * s, "red")
        ball(x - 20 * s, y + 80 * s, 18 * s, "gold")
        ball(x + 40 * s, y + 65 * s, 18 * s, "deepskyblue")
        ball(x + 80 * s, y + 50 * s, 18 * s, "magenta")
        ball(x - 50 * s, y + 130 * s, 18 * s, "deepskyblue")
        ball(x + 5 * s, y + 145 * s, 18 * s, "red")
        ball(x + 55 * s, y + 125 * s, 18 * s, "gold")
        ball(x - 30 * s, y + 205 * s, 16 * s, "magenta")
        ball(x + 20 * s, y + 215 * s, 16 * s, "red")
        ball(x - 5 * s, y + 255 * s, 14 * s, "gold")

| Put it with your other functions, **after** ``rectangle``, ``triangle``, ``ball`` and ``star``, because it uses them.
| Then replace all the old tree lines (the trunk, the three layers, the star and the ten balls) with one line:

.. code-block:: python

    # ---------- the tree ----------
    tree(-80, -200, 1)

| Run it. The picture should look **exactly** the same as before. That's how you know the function is right.

----

Check your understanding
----------------------------------------

.. multichoice::

    What does ``tree(100, -200, 0.5)`` draw?

    [ ] A full-size tree at (100, -200) | 0.5 is the scale, so it's half size.
    [x] A half-size tree with the bottom of its trunk at (100, -200) | Correct.
    [ ] A tree at x = 0.5 | The third value is the scale, not a position.
    [ ] Half a tree | Every part is drawn, just smaller.

.. multichoice::

    Why is the star at ``y + 323 * s`` and not just ``y + 323``?

    [x] So the star stays on top of the tree when the tree is made smaller or bigger | Correct. A half-size tree is only 161.5 high, so its star must move down too.
    [ ] Because the star is gold | The colour doesn't change its position.
    [ ] To make the star spin | Nothing spins.
    [ ] Because 323 is too big for Python | Python is fine with big numbers.

.. multichoice::
    :torf:

    After adding the tree function, ``tree(-80, -200, 1)`` should draw exactly the same tree as the old code.

    [x] True | Correct. At (-80, -200) and scale 1, every measurement is the same as before.
    [ ] False | Every value works out the same as the old code when x = -80, y = -200 and s = 1.

.. fillin::

    tree(100, -200, 0.5)

    The trunk is 40 × 0.5 = @@20@@ pixels wide.
    The bottom layer is 260 × 0.5 = @@130@@ pixels wide.
    The star's top point is at y = -200 + 323 × 0.5 = @@-38.5@@
    The first ball is at x = 100 - 70 × 0.5 = @@65@@

| Drag the right values into the trunk and bottom layer lines.

.. cloze:: python

    def tree(x, y, s):
        rectangle(x - 20 * @@s@@, @@y@@, 40 * s, 45 * s, "saddlebrown")
        triangle(@@x@@, y + 40 * s, @@260@@ * s, 110 * s, "darkgreen")

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Add a small tree (scale 0.4) on the right of the snow, with the bottom of its trunk at (280, -190).
    2. Draw a row of three trees at scale 0.5, with their trunks at x = -250, -100 and 50, all at y = -200. (Take out the big tree first.)
    3. **Challenge:** the full tree is 323 high. What is the biggest scale that fits between y = -200 and the top of the screen (y = 350)? Draw it.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    tree(280, -190, 0.4)

            .. tab-item:: Q2

                .. code-block:: python

                    tree(-250, -200, 0.5)
                    tree(-100, -200, 0.5)
                    tree(50, -200, 0.5)

            .. tab-item:: Q3

                | The space is 350 - (-200) = 550 high. 550 ÷ 323 = 1.7 (to 1 decimal place).

                .. code-block:: python

                    tree(-80, -200, 1.7)

----

The program so far
----------------------------------------

| Download: :download:`ext1_tree.py <files/ext1_tree.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/ext1_tree.py
        :language: python
