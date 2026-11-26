====================================================
Level 6: Spreading things out
====================================================

| In the random scene, trees and snowmen often land on top of each other, because each one is placed without looking at where the others went.
| At this level you will split each area into **slots**, one for each tree or snowman, so they are spread out and never overlap.

.. image:: images/ext5_scene.png
    :width: 300px
    :alt: Level 5: two trees and two snowmen overlapping each other

.. image:: images/ext6_spread.png
    :width: 300px
    :alt: Level 6: trees and snowmen spread out evenly

| Before (left) and after (right).

----

Slots
----------------------------------------

| Suppose there are 3 trees. Split the tree area into 3 equal slots and put one tree in the middle of each slot.

.. image:: images/ext6_slots.png
    :width: 450px
    :align: center
    :alt: The tree area from -340 to 60 split into three slots 133 wide, with a tree in the middle of each slot

* **Width of each slot:** ``gap = (TREE_RIGHT - TREE_LEFT) / count``. Here (60 - (-340)) ÷ 3 = 400 ÷ 3 = 133.
* **Middle of slot number i:** ``TREE_LEFT + i * gap + gap / 2``. The ``for`` loop counts i = 0, 1, 2, so the first slot is number 0.
* **Biggest tree that fits:** a full-size tree is 260 wide, so the biggest scale that fits in a slot is ``gap / 260``.

| Now the area is where the **whole** tree must fit, not just its middle, so we make the areas a little wider:

.. code-block:: python

    # ---------- areas: where each kind of thing must fit ----------
    TREE_LEFT, TREE_RIGHT, TREE_BOTTOM, TREE_TOP = -340, 60, -200, -175
    SNOWMAN_LEFT, SNOWMAN_RIGHT, SNOWMAN_BOTTOM, SNOWMAN_TOP = 90, 340, -235, -195
    PRESENT_LEFT, PRESENT_RIGHT, PRESENT_BOTTOM, PRESENT_TOP = -330, 270, -330, -255

----

Trees in slots
----------------------------------------

.. code-block:: python

    # ---------- trees: one in each slot ----------
    count = random.randint(2, 3)
    gap = (TREE_RIGHT - TREE_LEFT) / count        # width of each slot
    biggest = gap / 260                           # a tree is 260 wide at scale 1
    for i in range(count):
        x = TREE_LEFT + i * gap + gap / 2         # middle of slot number i
        y = random.randint(TREE_BOTTOM, TREE_TOP)
        s = biggest * random.randint(7, 10) / 10  # 70% to 100% of the biggest that fits
        tree(x, y, s)

| This time the random count is saved in a variable called ``count``, because we need it twice: to work out the gap, and for the loop.
| ``random.randint(7, 10) / 10`` gives 0.7 to 1.0, so each tree is between 70% and 100% of the biggest size that fits. That keeps a bit of variety.

----

Snowmen in slots
----------------------------------------

.. code-block:: python

    # ---------- snowmen: one in each slot ----------
    count = random.randint(1, 3)
    gap = (SNOWMAN_RIGHT - SNOWMAN_LEFT) / count
    biggest = gap / 100                           # a snowman is 100 wide at scale 1
    if biggest > 0.6:
        biggest = 0.6                             # not bigger than the trees
    for i in range(count):
        x = SNOWMAN_LEFT + i * gap + gap / 2
        y = random.randint(SNOWMAN_BOTTOM, SNOWMAN_TOP)
        s = biggest * random.randint(7, 10) / 10
        snowman(x, y, s)

| If there is only one snowman, his slot is 250 wide, so he could be scale 2.5: taller than the screen!
| The ``if`` stops that: if ``biggest`` is more than 0.6, it is set back to 0.6.

----

Check your understanding
----------------------------------------

.. multichoice::

    The tree area is 400 wide and there are 2 trees. How wide is each slot?

    [ ] 400 | That's the whole area.
    [x] 200 | Correct. 400 ÷ 2 = 200
    [ ] 100 | That would be 4 slots.
    [ ] 800 | Divide, don't multiply.

.. multichoice::

    Why is the middle of the first slot ``TREE_LEFT + gap / 2`` and not ``TREE_LEFT``?

    [x] TREE_LEFT is the left edge of the slot; half a gap further right is its middle | Correct. When i = 0, ``i * gap`` is 0.
    [ ] Because the first slot is number 1 | The loop starts at 0.
    [ ] To make the tree smaller | The scale makes it smaller.
    [ ] Because gap is always 2 | gap depends on the count.

.. multichoice::

    What does the ``if biggest > 0.6:`` line stop?

    [ ] Snowmen being too small | It stops them being too big.
    [x] A single snowman being drawn far too big | Correct. With one snowman, the slot is very wide.
    [ ] More than 3 snowmen | ``randint(1, 3)`` controls how many.
    [ ] Snowmen overlapping the trees | The areas do that.

.. fillin::

    TREE_LEFT = -340, TREE_RIGHT = 60, count = 2

    gap = (60 - (-340)) ÷ 2 = @@200@@
    Middle of slot 0 = -340 + 0 × 200 + 100 = @@-240@@
    Middle of slot 1 = -340 + 1 × 200 + 100 = @@-40@@
    Biggest scale that fits = 200 ÷ 260 = 0.77 (to 2 decimal places)

| Drag the right values into the slot code.

.. cloze:: python

    gap = (TREE_RIGHT - TREE_LEFT) / @@count@@
    biggest = gap / @@260@@
    for i in range(count):
        x = TREE_LEFT + @@i@@ * gap + gap / @@2@@

----

Practice
----------------------------------------

.. admonition:: Tasks

    1. Allow 2 to 5 trees. What happens to their size when there are 5?
    2. Trees in neat slots can look too tidy. Jiggle each tree's x by a random amount from -15 to 15 pixels.
    3. **Challenge:** trees further back look smaller. Make each tree's scale depend on its y: the higher up it is, the smaller it is. Use ``s = biggest * (1 - (y - TREE_BOTTOM) / 100)``.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                | With 5 trees each slot is only 80 wide, so the trees are at most 80 ÷ 260 = about 0.3 scale: quite small.

                .. code-block:: python

                    count = random.randint(2, 5)

            .. tab-item:: Q2

                .. code-block:: python

                    x = TREE_LEFT + i * gap + gap / 2 + random.randint(-15, 15)

            .. tab-item:: Q3

                | y goes from -200 (front) to -175 (back). At the front ``y - TREE_BOTTOM`` is 0, so the tree is full size. At the back it is 25, so the tree is 25% smaller.

                .. code-block:: python

                    s = biggest * (1 - (y - TREE_BOTTOM) / 100)

----

The program so far
----------------------------------------

| Download: :download:`ext6_spread.py <files/ext6_spread.py>`

.. dropdown:: Show the full program
    :icon: code

    .. literalinclude:: files/ext6_spread.py
        :language: python
