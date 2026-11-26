====================================================
Level 2: A snowman function
====================================================

| Now do the same for the snowman: one function, ``snowman(x, y, s)``, that draws a snowman anywhere at any size.

.. image:: images/ext2_snowman_sizes.png
    :width: 450px
    :align: center
    :alt: Three snowmen drawn by the snowman function at scale 1, 0.6 and 0.35, each with a red dot at the bottom-middle of the body

----

Measure from one point
----------------------------------------

| For the snowman, (x, y) is the **bottom-middle of his body**, where he sits on the snow. In the first tutorial that was (170, -215).
| Work out how far each part is from (170, -215):

.. list-table::
    :header-rows: 1

    * - Part
      - Old code
      - How far from (170, -215)
      - New code
    * - Middle snowball
      - ``snowball(170, -120, 35)``
      - 0 across, 95 up
      - ``snowball(x, y + 95 * s, 35 * s)``
    * - Left eye
      - ``ball(161, -22, 6, "black")``
      - 9 left, 193 up
      - ``ball(x - 9 * s, y + 193 * s, 6 * s, "black")``
    * - Hat brim
      - ``rectangle(145, -7, 50, 6, "firebrick")``
      - 25 left, 208 up
      - ``rectangle(x - 25 * s, y + 208 * s, 50 * s, 6 * s, "firebrick")``

| Then every measurement is multiplied by the scale ``s``, just like the tree. That includes the radius of each snowball and the size of each dot.

----

The snowman function
----------------------------------------

.. code-block:: python

    def snowman(x, y, s):
        # a snowman; (x, y) is the bottom-middle of his body
        # s is the scale: 1 = full size, 0.5 = half size
        snowball(x, y, 50 * s)                           # body
        snowball(x, y + 95 * s, 35 * s)                  # middle
        snowball(x, y + 160 * s, 25 * s)                 # head
        ball(x - 9 * s, y + 193 * s, 6 * s, "black")     # eyes
        ball(x + 9 * s, y + 193 * s, 6 * s, "black")
        triangle(x, y + 187 * s, 10 * s, -12 * s, "orange")   # carrot nose
        ball(x, y + 145 * s, 7 * s, "black")             # buttons
        ball(x, y + 127 * s, 7 * s, "black")
        ball(x, y + 109 * s, 7 * s, "black")
        rectangle(x - 25 * s, y + 208 * s, 50 * s, 6 * s, "firebrick")    # hat brim
        rectangle(x - 15 * s, y + 213 * s, 30 * s, 32 * s, "firebrick")   # hat top

| Put it after the ``snowball`` function. Then replace all the old snowman lines with:

.. code-block:: python

    # ---------- snowman ----------
    snowman(170, -215, 1)

| Run it. Again, the picture should look exactly the same as before.

----

Check your understanding
----------------------------------------

.. multichoice::

    In the old code the right eye was ``ball(179, -22, 6, "black")``. What is it in the function?

    [ ] ``ball(x + 179 * s, y - 22 * s, 6 * s, "black")`` | Those are the old positions, not the distances from (170, -215).
    [x] ``ball(x + 9 * s, y + 193 * s, 6 * s, "black")`` | Correct. 179 - 170 = 9 and -22 - (-215) = 193.
    [ ] ``ball(x - 9 * s, y + 193 * s, 6 * s, "black")`` | That's the left eye.
    [ ] ``ball(x + 9, y + 193, 6, "black")`` | Without ``* s``, the eye wouldn't move or shrink with the snowman.

.. multichoice::

    What would happen if you forgot ``* s`` on the **radius** of the head: ``snowball(x, y + 160 * s, 25)``?

    [x] Small snowmen would have a head that is too big | Correct. The head would always have radius 25.
    [ ] The head would disappear | It still draws, just at the wrong size.
    [ ] The snowman would be upside down | Nothing turns over.
    [ ] Nothing would change | It only looks right when s = 1.

.. fillin::

    snowman(0, -230, 0.5)

    The body has radius 50 × 0.5 = @@25@@
    The middle snowball sits at y = -230 + 95 × 0.5 = @@-182.5@@
    The hat top is 32 × 0.5 = @@16@@ pixels high.

| Put these lines in order from the bottom of the snowman to the top.

.. ordering:: python

    snowball(x, y, 50 * s)
    snowball(x, y + 95 * s, 35 * s)
    snowball(x, y + 160 * s, 25 * s)
    rectangle(x - 25 * s, y + 208 * s, 50 * s, 6 * s, "firebrick")
    rectangle(x - 15 * s, y + 213 * s, 30 * s, 32 * s, "firebrick")

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Make the snowman smaller: scale 0.7, still at (170, -215).
    2. Draw a snow family: the full-size snowman, plus two snow children at scale 0.4 standing at (260, -230) and (300, -250).
    3. **Challenge:** add a ``hat_colour`` parameter to ``snowman`` so each snowman can have a different hat colour. Draw one with a ``"royalblue"`` hat.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    snowman(170, -215, 0.7)

            .. tab-item:: Q2

                .. code-block:: python

                    snowman(170, -215, 1)
                    snowman(260, -230, 0.4)
                    snowman(300, -250, 0.4)

            .. tab-item:: Q3

                | Add the new parameter, then use it in the two hat lines:

                .. code-block:: python

                    def snowman(x, y, s, hat_colour):
                        # ... the other lines stay the same ...
                        rectangle(x - 25 * s, y + 208 * s, 50 * s, 6 * s, hat_colour)
                        rectangle(x - 15 * s, y + 213 * s, 30 * s, 32 * s, hat_colour)

                    snowman(170, -215, 1, "royalblue")

                | Every call to ``snowman`` now needs a hat colour as well.

----

The program so far
----------------------------------------

| Download: :download:`ext2_snowman.py <files/ext2_snowman.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/ext2_snowman.py
        :language: python
