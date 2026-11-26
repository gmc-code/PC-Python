====================================================
Level 3: Presents that scale
====================================================

| The ``present`` function already lets you choose the size of the box. But the ribbon is always 8 wide and the bow dots are always 12, whatever the size.
| On a tiny present the ribbon is far too thick, and on a big present it is far too thin.
| At this level you will make the ribbon and bow **grow and shrink with the box**.

.. image:: images/ext3_present_sizes.png
    :width: 450px
    :align: center
    :alt: Top row: old presents at sizes 20, 50, 100 and 150 with the same ribbon and bow. Bottom row: new presents where the ribbon and bow get bigger with the box

----

Measurements as a fraction of the size
----------------------------------------

| In the old function, the box was size 50 and the ribbon was 8. 8 is about **one sixth** of 50.
| The bow dots were 12, which is about **one quarter** of 50.
| So instead of fixed numbers, we work them out from the size:

.. code-block:: python

    ribbon = size / 6                # ribbon width
    bow = size / 4                   # bow dot size

| ``ribbon`` and ``bow`` are **variables** that only exist inside the function. Giving them names makes the rest of the code easier to read.

----

The new present function
----------------------------------------

.. code-block:: python

    def present(x, y, size, box_colour, ribbon_colour):
        # a square box with a ribbon cross and a bow on top
        # the ribbon and bow grow and shrink with the size of the box
        ribbon = size / 6                # ribbon width
        bow = size / 4                   # bow dot size
        rectangle(x, y, size, size, box_colour)
        rectangle(x + size / 2 - ribbon / 2, y, ribbon, size, ribbon_colour)
        rectangle(x, y + size / 2 - ribbon / 2, size, ribbon, ribbon_colour)
        ball(x + size / 2 - bow / 2, y + size + bow / 3, bow, ribbon_colour)
        ball(x + size / 2 + bow / 2, y + size + bow / 3, bow, ribbon_colour)

| What changed:

* ``- 4`` became ``- ribbon / 2``: move left by half the ribbon, so it is centred.
* ``8`` became ``ribbon``.
* The bow dots are now half a dot to each side of the middle (``bow / 2``), sitting a third of a dot above the box (``bow / 3``).
* ``12`` became ``bow``.

| Replace your old ``present`` function with this one. The calls to ``present`` don't change at all: they still give x, y, size and two colours.

.. image:: images/ext3_presents.png
    :width: 300px
    :align: center
    :alt: The Christmas scene with the new presents

----

Check your understanding
----------------------------------------

.. multichoice::

    Why is the ribbon ``size / 6`` instead of ``8``?

    [x] So the ribbon gets thicker on big presents and thinner on small ones | Correct.
    [ ] Because 6 is bigger than 8 | ``size / 6`` depends on the size of the box.
    [ ] To change the ribbon colour | The colour comes from ``ribbon_colour``.
    [ ] So there are 6 ribbons | There are still two ribbons.

.. multichoice::

    Do the lines that **call** ``present`` (like ``present(-230, -215, 50, "red", "gold")``) need to change?

    [ ] Yes, they need a ribbon size | The function works out the ribbon size itself.
    [x] No, they still give x, y, size and two colours | Correct. Only the inside of the function changed.
    [ ] Yes, they need to use ``size / 6`` | That is worked out inside the function.
    [ ] Yes, every present must be size 50 | Any size works.

.. fillin::

    present(0, -250, 60, "red", "gold")

    The ribbon is 60 ÷ 6 = @@10@@ pixels wide.
    The bow dots are 60 ÷ 4 = @@15@@ pixels across.
    The ribbon going up starts at x = 0 + 30 - 5 = @@25@@

.. gapfill::
    :instructions: Choose the right code for each gap:

    ribbon = size / @@6|4|8@@
    bow = size / @@4|6|12@@
    rectangle(x + size / 2 - @@ribbon / 2|4|ribbon@@, y, ribbon, size, ribbon_colour)

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Add a big present, size 90, on the right of the snow at (220, -330).
    2. Make the ribbon thinner on every present: one eighth of the size.
    3. **Challenge:** stack three presents into a pile at x = -320: sizes 60, 45 and 30, each one sitting on top of the one below and centred. (Hint: the bottom present starts at y = -320 and is 60 high.)

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                .. code-block:: python

                    present(220, -330, 90, "purple", "white")

            .. tab-item:: Q2

                .. code-block:: python

                    ribbon = size / 8

            .. tab-item:: Q3

                | Each present starts just above the bow of the one below. To centre it, move it right by half the difference in size: (60 - 45) ÷ 2 = 7.5, and (60 - 30) ÷ 2 = 15.

                .. code-block:: python

                    present(-320, -320, 60, "red", "gold")
                    present(-312.5, -245, 45, "royalblue", "white")
                    present(-305, -190, 30, "seagreen", "gold")

----

The program so far
----------------------------------------

| Download: :download:`ext3_presents.py <files/ext3_presents.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/ext3_presents.py
        :language: python
