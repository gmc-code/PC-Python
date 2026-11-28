==========================
Match - Case
==========================

| Match-case statements are in python from 3.10. 
| Python refers to this as structural pattern matching.
| Match-case statements can be used for what is known as switch-case statements in general use in other languages.
| See: https://docs.python.org/3/whatsnew/3.10.html#pep-634-structural-pattern-matching
| See: https://www.youtube.com/watch?v=-79HGfWmH_w
| See: https://github.com/mCodingLLC/VideosSampleCode/blob/master/videos/039_the_hottest_new_feature_coming_in_python_310_structural_pattern_matching___match_statement/match_statement.py
| See: https://peps.python.org/pep-0636/
| See: https://datagy.io/python-switch-case/

Syntax Summary
--------------

.. code-block:: python

    match subject:
        case "exact value":                 # literal pattern
            ...
        case "a" | "b" | "c":               # alternatives (or)
            ...
        case int(n) if n > 10:              # type check plus a guard
            ...
        case ["go", direction]:             # list pattern; binds direction
            ...
        case (x, y):                        # tuple pattern; binds x and y
            ...
        case {"name": name, "age": age}:    # dictionary pattern
            ...
        case other:                         # catch-all that keeps the value
            ...
        case _:                             # wildcard: matches anything
            ...

.. list-table::
    :widths: 36 34 30
    :header-rows: 1

    *   - **Pattern**
        - **Example**
        - **Matches**
    *   - Literal
        - ``case 404:``
        - exactly ``404``
    *   - Alternatives ``|``
        - ``case "y" | "yes":``
        - either value
    *   - Wildcard ``_``
        - ``case _:``
        - anything (put it last)
    *   - Capture variable
        - ``case other:``
        - anything, stored in ``other``
    *   - Guard ``if``
        - ``case n if n < 0:``
        - only when the condition is True
    *   - Sequence
        - ``case [first, second]:``
        - a list or tuple of exactly 2 items
    *   - Star in a sequence
        - ``case ["add", *items]:``
        - ``"add"`` followed by any number of items
    *   - Capture with ``as``
        - ``case ("n" | "north") as d:``
        - either value, stored in ``d``
    *   - Tuple coordinates
        - ``case (0, y):``
        - any point with x = 0
    *   - Dictionary
        - ``case {"type": "circle", "r": r}:``
        - dicts with those keys (extra keys allowed)
    *   - Type
        - ``case str():`` / ``case int(n):``
        - any string / any int (stored in ``n``)

.. admonition:: How match-case works
    :class: tip

    - Python checks the ``case`` patterns **from top to bottom** and runs only the **first** one that matches.
    - There is no "fall through" to the next case and no ``break`` is needed.
    - If nothing matches and there is no ``case _:``, nothing happens.
    - Match-case needs **Python 3.10 or newer**.

----

| Match-case can be used to match all the simple data types: string, numbers, booleans, lists, tuples, sets, dictionaries.

----

Match-case
--------------------------------

| Match case can be used to replace lengthy if-elif blocks, making the alternatives more readable.
| An example of a simple if-elif block is below.

.. code-block:: python

    age_flag = False
    if age_flag == True:
        print("Entry permitted")
    elif age_flag ==  False:
        print("No entry until you reach 13 years of age.")


| In the simple pattern below, the subject is checked against each case pattern, in order, till a match is found.

.. code-block:: python

    match subject:
        case <pattern_1>:
            <action_1>
        case <pattern_2>:
            <action_2>

| The example, above, of an if-elif block rewritten as a match-case block is below..

.. code-block:: python

    age_flag = False
    match age_flag:
        case True:
            print("Entry permitted")
        case False:
            print("No entry until you reach 13 years of age.")


----

.. admonition:: Tasks

    1. Rewrite the selection-based code below to use match-case.

        .. code-block:: python

            action = "rest"
            if action == "rest":
                print("resting")
            elif action == "go":
                print("continuing")


----

Case Alternatives
--------------------------------

| Several alternatives can be used in a single pattern using the pipe symbol for ``or``: ``|``.
| In the code below, 3 different forms of each direction are allowed.
| To go north, the user can enter "N" or "north" or "go north".

.. code-block:: python

    def do_action(action):
        match action:
            case "N" | "north" | "go north":
                print("going north")

    do_action("N")
    do_action("north")
    do_action("go north")


----

.. admonition:: Tasks

    1. Add similar code, with 3 options each, for going south, east or west.

        .. code-block:: python

            def do_action(action):
                match action:
                    case "N" | "north" | "go north":
                        print("going north")

----

Wildcard
--------------------------------

| If an exact match is not found, the last case, if provided, will be used as the matching case.
| The wildcard ``_`` is usually used when it is not referred to again in the code block.
| The unmatched "NW" triggers the ``case _:`` statement.

.. code-block:: python

    def do_action(action):
        match action:
            case "N" | "north" | "go north":
                print("going north")
            case "W" | "west" | "go west":
                print("going west")
            case _:
                print("Not a valid direction")

    do_action("NW")

----

.. admonition:: Tasks

    1. Add a wildcard code, to respond to an unmatched action, with a ``print("Not a valid action")`` statement.

        .. code-block:: python

            def do_action(action):
                match action:
                    case "get" | "pick up":
                        print("pick up item")

----

Variable instead of Wildcard
--------------------------------

| Instead of using the wildcard ``_``, another variable, such as ``other``, can be used so that it may be referred to in the following case block code. 

.. code-block:: python

    def do_action(action):
        match action:
            case "N" | "north" | "go north":
                print("going north")
            case "W" | "west" | "go west":
                print("going west")
            case other:
                print(f"{other} is not a valid direction")

    do_action("NW")

----

.. admonition:: Tasks

    1. Add a final case using ``other``, to respond to an unmatched action, with a message indicating the invalid action.

        .. code-block:: python

            def do_action(action):
                match action:
                    case "north" | "go north":
                        print("going north")
                    case "get" | "pick up":
                        print("pick up item")

            do_action("NW")

----

Splitting multi-word strings into a list for complex matching
----------------------------------------------------------------

| A text string can be split into a list of words.
| e.g The string, ``"go north"``, can be split using ``"go north".split()``. It results in the list ``["go", "north"]``.
| This not only allows flexibility in the forms that can be matched, but allows part of the string to be bound to a variable.
| The action "get sword" can be matched with ``["get", obj]``, allowing ``obj`` to be used in the print statement, which will be ``"picking up sword"``.

.. code-block:: python

    def do_action(action):
        match action.split():
            case ["get", obj] | ["pick", "up", obj] | ["pick", obj, "up"]:
                print(f"picking up {obj}")

    do_action("get sword")

----

.. admonition:: Tasks

    1. Add a case to match these patterns: ``"go north"``, ``"to the south"``, ``"east is the way"``; and print out ``"going "`` and the direction.

        .. code-block:: python

            def do_action(action):
                match action.split():
                    case ["get", obj] | ["pick", "up", obj] | ["pick", obj, "up"]:
                        print(f"picking up {obj}")


            do_action("to the west")

----

Splitting with the use of as to capture the alternative used
----------------------------------------------------------------

| Part of the split string may have several alternatives that can be captured using ``as``.
| In the example below, an action like ``"go north"`` is split into the list ``["go", "north"]``.
| ``"go south"`` is split into the list ``["go", "south"]``.
| ``"go east"`` is split into the list ``["go", "east"]``.
| ``"go west"`` is split into the list ``["go", "west"]``.
| Each list has the same pattern: ``"go direction"``.
| ``("north" | "south" | "east" | "west") as direction`` captures the direction used.

.. code-block:: python

    def do_action(action):
        match action.split():
            case ["go", ("north" | "south" | "east" | "west") as direction]:
                print(f"going {direction}")

    do_action("go west")

---

.. admonition:: Tasks

    1. Write similar code to capture the weapon from these alternatives: "use dagger", "use sword", "use spear". Print out a statement indicating which weapon was used.

----

Guard pattern: Combing a condition in a case
----------------------------------------------------------------

| In the first case statement below, a condition is added using ``if weapon in weapons``.
| The case only applies if the condition is met.
| The list of weapons is: ``weapons = ["dagger", "sword", "spear"]``.
| In executing ``do_action("use sword", weapons)``, the first case statement will check to see if the weapon, sword, is in the weapons list.

| The second action with the crossbow will result in the print statement indicating that the weapon can't be used.

.. code-block:: python

    def do_action(action, weapons):
    match action.split():
        case ["use", weapon] if weapon in weapons:
            print(f"using {weapon}")
        case ["use", _]:
            print(f"Can't use that weapon.")

    weapons = ["dagger", "sword", "spear"]
    do_action("use sword", weapons)
    do_action("use crossbow", weapons)

----

.. admonition:: Tasks

    1. Modify the code below in 3 places to include a guard pattern that checks to see if the direction is allowed.

        .. code-block:: python

            def do_action(action):
                match action.split():
                    case ["go", ("north" | "south" | "east" | "west") as direction]:
                        print(f"going {direction}")

            allowed_directions = ["north", "south", "east"]
            do_action("go west")

----

Using the unpacking operator on a list
--------------------------------------

| Put the asterisk (*) in front of a variable name to pack the leftover elements into a list and assign it to a variable.
| In the example below, ``a`` is assigned the value ``1`` and ``b`` the rest of the list.

.. code-block:: python

    nums = [1, 2, 3, 4, 5, 6, 7]
    a, *b = nums
    print(a)   # 1
    print(b)   # [2, 3, 4, 5, 6, 7]

| THis allows multiple weapons to be used in the example below.
| From the string, ``"use dagger sword spear"``, a list of multiple weapons can be collected using ``*weapons``.
| This list, ``["dagger", "sword", "spear"]``, can then then be iterated over to do something with each weapon.


.. code-block:: python

    def do_action(action):
        match action.split():
            case ["use", *weapons]:
                for w in weapons:
                    print(f"using {w}")
            case ["use", weapon]:
                print(f"using {weapon}")
            case ["use", _]:
                print(f"Can't use that weapon.")

    do_action("use dagger sword spear")
    do_action("use crossbow")

----

.. admonition:: Tasks

    1. The code below has a case statement for ``"look north"``. Add a case statement for ``"look north south east"``.

        .. code-block:: python

            def do_action(action):
                match action.split():
                    case ["look", direction]:
                        print(f"looking {direction}")

            do_action("look north")
            do_action("look north south east")

----

Structure Matching lists or tuples
---------------------------------------

| The length of a list or tuple can be used in the structure matching below. 

.. code-block:: python

    def list_match(values):
        match values:
            case [a]:
                print(f'Only one item: {a}')
            case [a, b]:
                print(f'Two items: {a}, {b}')
            case [a, b, c]:
                print(f'Three items: {a}, {b}, and {c}')
            case [a, b, c, *rest]:
                print(f'More than three items: {a}, {b}, {c}, as well as: {rest}')

    list_match([1])
    list_match((2, 3))
    list_match((4, 5, 6))
    list_match((9, 8, 7, 6, 5, 4))

----

.. admonition:: Tasks

    1. A silly maths function does different things with a list of values depending in the number of elements in the list. 
    Complete the code below by filling in the square brackets and the curly brackets. Some parts are done already. 
    Here are the silly rules: for 1 element in the list, square it. 
    For 2 elements raise a to the power of b using the inbuilt pow function. 
    For 3 elements, multiply the first two then use floor division with the third. 
    For more than 3 elements, add the first 3 then subtract the sum of the rest.

        .. code-block:: python

            def list_maths(values):
                match values:
                    case []:
                        print(f'Only one item: {}')
                    case []:
                        print(f'Two items: {pow(a, b)}')
                    case []:
                        print(f'Three items: {}')
                    case [a, b, c, *rest]:
                        print(f'More than three items: { - sum(rest)}')

            list_maths([3])
            list_maths((2, 3))
            list_maths((4, 5, 6))
            list_maths((9, 8, 7, 6, 5, 4))

----

Matching tuples for coordinates
--------------------------------

| Other objects, apart from strings can be matched. 
| An example with a tuple is below.

.. code-block:: python

    def do_point(point):
        match point:
            case (0, 0):
                print("Origin")
            case (0, y):
                print(f"{y} on the Y axis")
            case (x, 0):
                print(f"{x} on the X axis")
            case (x, y):
                print(f"{x} on the X axis, {y} on the Y axis")
            case _:
                print("Invalid point")

    point_1 = (2, 3)
    do_point(point_1)

----

.. admonition:: Tasks

    1. Modify the curly brackets below to give feedback using the variables from the case statements used in playing a game of cards.

        .. code-block:: python

            def play_card(card):
                match card:
                    case (face_value, "Hearts"):
                        print(f"{} of Hearts wins")
                    case ("A", suit):
                        print(f"Ace of {} wins")
                    case (face_value, suit):
                        print(f"{} of {} looses")
                    case _:
                        print("Dodgy card. Get a new deck.")

            card_1 = ("A", "Hearts")
            play_card(card_1)
            card_1 = ("A", "Clubs")
            play_card(card_1)
            card_1 = ("K", "Spades")
            play_card(card_1)

----

Matching sets
--------------------------------

| The code below matches the length of the set.


.. code-block:: python

    def do_setlength(values):
    match len(values):
        case 1:
            print(f'Only one item: {values}')
        case 2:
            print(f'Two items: {values}')
        case 3:
            print(f'Three items: {values}')
        case 4:
            print(f'More than three items: {values}')
        case _:
            print("error")

    new_set = {2, 3}     
    do_setlength(new_set)


----

Matching dictionaries
--------------------------------

| Dictionaries can be matched.
| The two cases below only differ in the first key: whether it is a pizza or a main meal.



.. code-block:: python

    def order_cost(order):
        match order:
            case {"pizza": type , "amount": amount, "per_item_cost": per_item_cost}:
                print(f"{amount} {type} pizza ${amount * per_item_cost}")
            case {"mains": type , "amount": amount, "per_item_cost": per_item_cost}:
                print(f"{amount} {type} ${amount * per_item_cost}")


    order_cost({"pizza": "Hawaiian", "amount": 2, "per_item_cost": 15})
    order_cost({"mains": "Chicken Parma", "amount": 1, "per_item_cost": 26})
    order_cost({"mains": "Chicken Saltimbocca", "amount": 1, "per_item_cost": 30})


----

.. admonition:: Tasks

    1. The above example has been redesigned to have a separate prices list, ``prices``, which is passed into the order_cost function.
    This makes it easier to alter the prices list and helps make it independent from the rest of the code.
    Extend the cases to include entrees. Add two entrees to the prices list. Make an order with an entree. 
    Sample entrees might be.g Focaccia $16, Aranchini $17.

        .. code-block:: python

            def order_cost(order, prices):
                match order:
                    case {"pizza": type , "amount": amount}:
                        print(f"{amount} {type} pizza ${amount * costs[type]}")
                    case {"mains": type , "amount": amount}:
                        print(f"{amount} {type} ${amount * costs[type]}")

            prices = {"Hawaiian": 15, "Chicken Parma": 26, "Chicken Saltimbocca": 30 }

            order_cost({"pizza": "Hawaiian", "amount": 2}, prices)
            order_cost({"mains": "Chicken Parma", "amount": 1}, prices)
            order_cost({"mains": "Chicken Saltimbocca", "amount": 1}, prices)

----

Checking Types in Python Match-Case Statements
---------------------------------------------------

| Python match-case statements can be used to check the **types** of something being passed in.
| In the code below, lists ``[ ]``, tuples ``( )`` and sets ``{ }`` are distinguished.


.. code-block:: python

    def list_or_tuple_or_set(var):
        match var:
            case list(a):
                return f"List, {a}"
            case tuple(a):
                return f"Tuple, {a}"
            case set(a):
                return f"Set, {a}"
            case _:
                return "Something else"

    print(list_or_tuple_or_set([1, 2]))
    print(list_or_tuple_or_set((3, 4)))
    print(list_or_tuple_or_set({5, 6}))

----

| In the example below, lists and tuples are nested within each other and their pattern distinguished. 


.. code-block:: python

    def nested_lists_tuples(var):
        match var:
            case list((list(), list())) as x:
                return f"List of 2 lists, {x}"
            case list((tuple(), tuple())) as x:
                return f"List of 2 tuples, {x}"
            case tuple((list(), list())) as x:
                return f"tuple of 2 lists, {x}"
            case _:
                return "Something else"

    print(nested_lists_tuples([[1, 2], [3, 4]]))
    print(nested_lists_tuples([(5, 6), (7, 8)]))
    print(nested_lists_tuples(([1, 4], [5, 2])))

----

.. admonition:: Tasks

    1. Run the 2 codes above and check the output.
    2. Create a nested_lists function with cases for a list, a list of 2 lists, a list of 3 lists and a list of 4 lists.

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`match_case_examples.py <files/match_case_examples.py>`

Example 1: Day type
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def day_type(day):
        match day.lower():
            case "saturday" | "sunday":
                return "weekend"
            case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
                return "school day"
            case _:
                return "not a day"

    for d in ["Saturday", "wednesday", "Funday"]:
        print(d, "->", day_type(d))

**Output:**

.. code-block:: text

    Saturday -> weekend
    wednesday -> school day
    Funday -> not a day


Example 2: HTTP status codes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def status_message(code):
        match code:
            case 200:
                return "OK"
            case 301 | 302:
                return "Moved"
            case 404:
                return "Not found"
            case n if 500 <= n < 600:
                return "Server error"
            case _:
                return "Unknown"

    for c in [200, 302, 404, 503, 999]:
        print(c, status_message(c))

**Output:**

.. code-block:: text

    200 OK
    302 Moved
    404 Not found
    503 Server error
    999 Unknown


Example 3: Grading with guards
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def grade(mark):
        match mark:
            case m if m >= 85:
                return "A"
            case m if m >= 70:
                return "B"
            case m if m >= 50:
                return "C"
            case _:
                return "D"

    print([grade(m) for m in [92, 74, 51, 30]])

**Output:**

.. code-block:: text

    ['A', 'B', 'C', 'D']


Example 4: A text adventure command parser
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def command(text):
        match text.split():
            case ["look"]:
                return "You look around."
            case ["go", ("north" | "south" | "east" | "west") as direction]:
                return f"You walk {direction}."
            case ["get", item]:
                return f"You pick up the {item}."
            case ["drop", *items] if items:
                return f"You drop: {', '.join(items)}."
            case []:
                return "Please type a command."
            case _:
                return "I don't understand."

    for t in ["look", "go west", "get torch", "drop key map", "", "fly"]:
        print(f"{t!r:15} {command(t)}")

**Output:**

.. code-block:: text

    'look'          You look around.
    'go west'       You walk west.
    'get torch'     You pick up the torch.
    'drop key map'  You drop: key, map.
    ''              Please type a command.
    'fly'           I don't understand.


Example 5: Where is the point?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def where(point):
        match point:
            case (0, 0):
                return "origin"
            case (0, y):
                return f"on the y-axis at y={y}"
            case (x, 0):
                return f"on the x-axis at x={x}"
            case (x, y) if x == y:
                return "on the line y = x"
            case (x, y):
                return f"at ({x}, {y})"

    for p in [(0, 0), (0, 5), (3, 0), (4, 4), (2, 7)]:
        print(p, where(p))

**Output:**

.. code-block:: text

    (0, 0) origin
    (0, 5) on the y-axis at y=5
    (3, 0) on the x-axis at x=3
    (4, 4) on the line y = x
    (2, 7) at (2, 7)


Example 6: Matching dictionaries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def area(shape):
        match shape:
            case {"type": "square", "side": s}:
                return s * s
            case {"type": "rectangle", "w": w, "h": h}:
                return w * h
            case {"type": "circle", "r": r}:
                return round(3.14159 * r * r, 1)
            case _:
                return None

    shapes = [
        {"type": "square", "side": 4},
        {"type": "rectangle", "w": 3, "h": 5, "colour": "red"},
        {"type": "circle", "r": 2},
        {"type": "triangle"},
    ]
    for s in shapes:
        print(s["type"], area(s))

**Output:**

.. code-block:: text

    square 16
    rectangle 15
    circle 12.6
    triangle None


Example 7: Checking types
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    def describe(value):
        match value:
            case bool():
                return "a Boolean"
            case int(n) if n < 0:
                return "a negative whole number"
            case int():
                return "a whole number"
            case float():
                return "a decimal"
            case str() if value == "":
                return "an empty string"
            case str():
                return "some text"
            case list() | tuple():
                return f"a collection of {len(value)} items"
            case _:
                return "something else"

    for v in [True, -4, 12, 2.5, "", "hi", [1, 2], {"a": 1}]:
        print(repr(v), "is", describe(v))

**Output:**

.. code-block:: text

    True is a Boolean
    -4 is a negative whole number
    12 is a whole number
    2.5 is a decimal
    '' is an empty string
    'hi' is some text
    [1, 2] is a collection of 2 items
    {'a': 1} is something else


| Notice ``case bool():`` comes before ``case int():``, because ``True`` and ``False`` also count as integers in Python.

Example 8: if-elif vs match-case
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    choice = "s"

    # if-elif version
    if choice == "r" or choice == "rock":
        print("if-elif: rock")
    elif choice == "p" or choice == "paper":
        print("if-elif: paper")
    elif choice == "s" or choice == "scissors":
        print("if-elif: scissors")
    else:
        print("if-elif: invalid")

    # match-case version
    match choice:
        case "r" | "rock":
            print("match: rock")
        case "p" | "paper":
            print("match: paper")
        case "s" | "scissors":
            print("match: scissors")
        case _:
            print("match: invalid")

**Output:**

.. code-block:: text

    if-elif: scissors
    match: scissors


.. admonition:: Common mistakes
    :class: warning

    - Putting ``case _:`` first. It matches everything, so the later cases never run.
    - Using ``or`` instead of ``|`` between alternatives: write ``case "y" | "yes":``.
    - Using a plain variable name to mean "equal to this variable": ``case limit:`` **captures** anything into ``limit``. Use a guard instead: ``case n if n == limit:``.
    - Forgetting that ``["go", d]`` only matches lists with **exactly** two items.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    @@match@@ answer:
        @@case@@ "y" @@|@@ "yes":
            print("Great!")
        case "n" | "no":
            print("Maybe next time")
        case @@_@@:
            print("Please answer yes or no")

.. fillin::

    def check(n):
        match n:
            case 0:
                return "zero"
            case x if x < 0:
                return "negative"
            case _:
                return "positive"

    print(check(0))      # @@zero@@
    print(check(-7))     # @@negative@@
    print(check(12))     # @@positive@@

.. fillin::

    def parse(text):
        match text.split():
            case ["buy", item]:
                return item
            case ["buy", *items]:
                return len(items)
            case _:
                return "?"

    print(parse("buy apples"))           # @@apples@@
    print(parse("buy milk eggs bread"))  # @@3@@
    print(parse("sell car"))             # @@?@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to complete the traffic light program.
    :show-code:

    def next_light(colour):
        @@match@@ colour.lower():
            @@case@@ "green":
                return "amber"
            case "amber" | @@"yellow"@@:
                return "red"
            case "red":
                return "green"
            case @@_@@:
                return "unknown"

    print(next_light("Amber"), next_light("blue"))

Code ordering
~~~~~~~~~~~~~

**Example 1:** Match a command with an argument.

.. ordering::

    command = "move 5"
    match command.split():
        case ["move", steps]:
            print("Moving", steps, "steps")
        case ["stop"]:
            print("Stopping")
        case _:
            print("Unknown command")

----

**Example 2:** Use a guard to sort numbers.

.. ordering::

    number = -3
    match number:
        case 0:
            print("zero")
        case n if n > 0:
            print("positive")
        case _:
            print("negative")

Extra multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which version of Python first included match-case?

        [x] 3.10 | Correct!
        [ ] 3.6 | Incorrect.
        [ ] 2.7 | Incorrect.
        [ ] 3.12 | Incorrect. It was added earlier, in 3.10.


    .. multichoice::

        How many case blocks run when several patterns could match?

        [x] Only the first one that matches | Correct!
        [ ] All the ones that match | Incorrect. There is no fall through.
        [ ] The last one that matches | Incorrect.
        [ ] None of them | Incorrect.


    .. multichoice::
        :delimiter: ##

        Which symbol separates alternatives in a case?

        [x] ``|`` ## Correct! For example: ``case "y" | "yes":``
        [ ] ``or`` ## Incorrect. Patterns use the pipe symbol.
        [ ] ``,`` ## Incorrect. A comma makes a sequence pattern.
        [ ] ``&`` ## Incorrect.


    .. multichoice::

        What does ``case _:`` do?

        [x] Matches anything that was not matched before | Correct!
        [ ] Matches only an empty string | Incorrect.
        [ ] Matches only None | Incorrect.
        [ ] Causes an error | Incorrect.


    .. multichoice::

        ``"get key".split()`` is matched against ``case ["get", item]:``. What is ``item``?

        [x] "key" | Correct! The second word is captured in item.
        [ ] "get" | Incorrect.
        [ ] ["key"] | Incorrect. item captures one value, not a list.
        [ ] "get key" | Incorrect.


    .. multichoice::

        What does ``case ["add", *things]:`` match?

        [x] A list starting with "add" followed by any number of items | Correct!
        [ ] Only ["add"] | Incorrect. It matches that too, but also longer lists.
        [ ] Lists with exactly two items | Incorrect.
        [ ] Any list containing "add" anywhere | Incorrect. "add" must be first.


    .. multichoice::

        What is the extra condition in ``case n if n > 100:`` called?

        [x] A guard | Correct!
        [ ] A wildcard | Incorrect.
        [ ] An alternative | Incorrect.
        [ ] A capture | Incorrect.


    .. multichoice::

        ``point = (0, 6)``. Which case matches first?

        [x] ``case (0, y):`` | Correct! x is 0, and y captures 6.
        [ ] ``case (x, 0):`` | Incorrect. The y value is 6, not 0.
        [ ] ``case (0, 0):`` | Incorrect. It is checked first but does not match.
        [ ] None of them | Incorrect.


    .. multichoice::

        Why should ``case bool():`` come before ``case int():``?

        [x] True and False also count as int, so int() would catch them first | Correct!
        [ ] bool() is faster | Incorrect.
        [ ] int() cannot match numbers | Incorrect.
        [ ] It must be alphabetical | Incorrect.
