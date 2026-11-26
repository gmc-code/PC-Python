====================================================
Christmas scene extension: introduction
====================================================

| In the Christmas scene tutorial you drew one tree, three presents and one snowman.
| In this extension you will turn the tree and the snowman into functions that can draw them **anywhere** and at **any size**.
| Then you will let Python choose **random** numbers, places and sizes, so every time you run the program you get a different scene.

.. image:: images/ext6_spread.png
    :width: 300px
    :alt: A random Christmas scene with trees, snowmen, presents and falling snow

.. image:: images/ext6_spread_b.png
    :width: 300px
    :alt: Another random Christmas scene from the same program

| Two scenes drawn by the same program.

----

The levels
----------------------------------------

.. list-table::
    :header-rows: 1
    :widths: 10 30 60

    * - Level
      - What you make
      - New skill
    * - 1
      - A tree function
      - Positions measured from (x, y), and scaling by multiplying
    * - 2
      - A snowman function
      - Using the same method again
    * - 3
      - Presents that scale
      - Measurements worked out as a fraction of the size
    * - 4
      - Random colours and places
      - The ``random`` module: ``randint`` and ``choice``
    * - 5
      - A random scene
      - Random numbers of things inside areas, and ``screen.tracer``
    * - 6
      - Spreading things out
      - Dividing an area into slots
    * - 7
      - A new scene every time you press Space
      - Key presses with ``screen.onkey``

----

The starting program
----------------------------------------

| You start with the finished program from the Christmas scene tutorial: :download:`ext0_start.py <files/ext0_start.py>`
| Run it to check it works before you start changing it.

.. image:: images/ext0_start.png
    :width: 300px
    :align: center
    :alt: The finished Christmas scene from the first tutorial

.. dropdown:: Show the starting program
    :icon: code

    .. literalinclude:: files/ext0_start.py
        :language: python

----

Check you remember
----------------------------------------

.. multichoice::

    In ``rectangle(-100, -200, 40, 45, "saddlebrown")``, what does ``40`` set?

    [ ] The x position | The x position is the first value, -100.
    [x] The width | Correct: x, y, width, height, colour.
    [ ] The height | The height is 45.
    [ ] How far the turtle turns | ``rectangle`` doesn't take a turning angle.

.. multichoice::

    Why do we put repeated drawing code into a function?

    [x] So we can draw the same thing again with one line, changing only the values we give it | Correct.
    [ ] Because Python can't draw without functions | You can draw without functions, but you repeat a lot of code.
    [ ] To make the program run slower | Functions don't make it slower.
    [ ] So the picture is always the same | Functions let you change things easily.
