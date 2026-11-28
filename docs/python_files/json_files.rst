==========================
json files
==========================

| json files are common when working with APIs and configuration, settings and preference files.
| json stands for Java Script Object Notation but is independent of programming languages.

| See: https://docs.python.org/3/library/json.html#module-json
| Corey Schafer video See: https://www.youtube.com/watch?v=9N6a-VLBa2I&list=RDCMUCCezIgC97PvUuR4_gbFUs5g&start_radio=1&rv=9N6a-VLBa2I&t=1
| Socratica video See: https://www.youtube.com/watch?v=pTT7HMqDnJw&list=RDCMUCW6TXMZ5Pq6yL6_k5NZ2e0Q&index=2


| To minify json online see: https://onlinejsontools.com/minify-json
| To produce pretty json see: https://onlinejsontools.com/prettify-json

Syntax Summary
--------------

.. code-block:: python

    import json

    text = json.dumps(data, indent=4)      # Python -> JSON string   (s = string)
    data = json.loads(text)                # JSON string -> Python

    with open("files/data.json", "w") as f:
        json.dump(data, f, indent=4)       # Python -> JSON file
    with open("files/data.json", "r") as f:
        data = json.load(f)                # JSON file -> Python

.. list-table:: The four functions
    :widths: 22 26 26 26
    :header-rows: 1

    *   -
        - **From**
        - **To**
        - **Memory aid**
    *   - ``json.dumps()``
        - Python object
        - JSON **string**
        - dump **s**\ tring
    *   - ``json.loads()``
        - JSON **string**
        - Python object
        - load **s**\ tring
    *   - ``json.dump()``
        - Python object
        - JSON **file**
        - no s: file
    *   - ``json.load()``
        - JSON **file**
        - Python object
        - no s: file

.. list-table:: JSON and Python types
    :widths: 30 30 40
    :header-rows: 1

    *   - **JSON**
        - **Python**
        - **Example JSON**
    *   - object ``{ }``
        - ``dict``
        - ``{"name": "Ava", "age": 13}``
    *   - array ``[ ]``
        - ``list``
        - ``[1, 2, 3]``
    *   - string
        - ``str``
        - ``"hello"`` (double quotes only)
    *   - number
        - ``int`` / ``float``
        - ``42``, ``3.5``
    *   - ``true`` / ``false``
        - ``True`` / ``False``
        - lowercase in JSON
    *   - ``null``
        - ``None``
        -

.. list-table:: Useful options
    :widths: 40 60
    :header-rows: 1

    *   - **Option**
        - **Effect**
    *   - ``indent=4``
        - spreads the JSON over several lines so it is easy to read
    *   - ``sort_keys=True``
        - writes the keys in alphabetical order
    *   - ``ensure_ascii=False``
        - keeps characters like ``é`` and ``°`` instead of ``é``
    *   - ``data["key"][0]["name"]``
        - reaches into nested JSON: dictionary key, then list index, then key

.. admonition:: JSON rules
    :class: tip

    - Keys must be strings in **double quotes**: ``{"age": 13}`` not ``{'age': 13}``.
    - No trailing commas: ``[1, 2, 3,]`` is invalid JSON.
    - Tuples become lists, and number keys become strings, when saved as JSON.

----

Structure
---------------

| Imported json files are made up of structures like python dictionaries and lists.
| json uses key:value pairs in {} brackets.
| The simple json below looks like a python dictionary.

.. code::

    {"firstName":"Anna","lastName":"Smith"}

| json can use [] to make an array of values.

.. code::

    {"days30":["Apr","Jun","Sep","Nov"]}


| In the code below, the key of "employees" has a value consisting of a dictionary with 2 keys: "office_worker" and "writer".
| The "office_worker" key has a value that is an array of 2 objects, each in {}.

.. code::

    {
        "employees": {
            "office_worker": [
                {"firstName": "John", "lastName": "Doe", "gender": "Male"},
                {"firstName": "Peter", "lastName": "Jones", "gender": "Male"},
            ],
            "writer": {"firstName": "Anna", "lastName": "Smith", "gender": "Female"},
        }
    }


----

Loads
-------------------------------

| Use the **loads** function to convert a string to a json in the form of a dictionary.
| For conversion see: https://docs.python.org/3/library/json.html#encoders-and-decoders
| The full syntax is at: https://docs.python.org/3/library/json.html#json.loads
| Use the simple syntax:

.. py:function:: json.loads(string)

    :param string: a string containing a JSON document

    | Returns a json object from a string

----

json to dict
-------------------------------------

| The code below loads the json string, converting it to a dictionary.
| The employees are in two keys: office_worker as a list of employee dictionaries; writer as a dictionary.
| The code iterates through the list of office_worker dictionaries and prints the name of each office_worker using an f string.
| The code gets the writer dictionary and prints the name of the writer using an f string.


.. code-block:: python

    import json

    emp_str = """
    {
        "employees": {
            "office_worker": [
                {"firstName": "John", "lastName": "Doe", "gender": "Male"},
                {"firstName": "Peter", "lastName": "Jones", "gender": "Male"},
            ],
            "writer": {"firstName": "Anna", "lastName": "Smith", "gender": "Female"},
        }
    }
    """

    json_dict = json.loads(emp_str)
    # iterate over office_worker
    for emp in json_dict["employees"]["office_worker"]:
        print(f'{emp["firstName"]} {emp["lastName"]}')
    # writer
    emp = json_dict["employees"]["writer"]
    print(f'{emp["firstName"]} {emp["lastName"]}')

.. code-block::

    John Doe
    Peter Jones
    Anna Smith

----

Dumps
-------------

| Use the dumps function to convert a json object to a string.
| The full syntax is at: https://docs.python.org/3/library/json.html#json.dumps
| Use the simple syntax:

.. py:function:: json.dumps(json)

    :param json: a JSON object

    | Returns a string from a json object

| Use the syntax below for pretty printing:

.. py:function:: json.dumps(json, indent=4)

    :param json: a JSON object
    :param indent: the number of spaces to indent

    | Returns a string from a json object using indenting.

----

Printing specific keys from json objects
-----------------------------------------

| The code below deletes the gender keys then converts the json to a string, then prints it.

.. code-block:: python

    import json

    emp_str = """
    {
        "employees": {
            "office_worker": [
                {"firstName": "John", "lastName": "Doe", "gender": "Male"},
                {"firstName": "Peter", "lastName": "Jones", "gender": "Male"},
            ],
            "writer": {"firstName": "Anna", "lastName": "Smith", "gender": "Female"},
        }
    }
    """

    # convert to json object
    json_dict = json.loads(emp_str)
    # iterate over list of office workers
    for emp in json_dict["employees"]["office_worker"]:
        del emp["gender"]
    # delete key for writer
    del json_dict["employees"]["writer"]["gender"]


    # convert to a string
    data_str = json.dumps(json_dict)
    print(data_str)


.. code-block::

    {"employees": {"office_worker": [{"firstName": "John", "lastName": "Doe"}, {"firstName": "Peter", "lastName": "Jones"}],
    "writer": {"firstName": "Anna", "lastName": "Smith"}}}

----

Printing specific keys from json objects with indenting
--------------------------------------------------------------

| To print with indenting, in the code above, change the line ``data_str = json.dumps(json_dict)`` to ``data_str = json.dumps(json_dict, indent=4)``.
| The indented output is below.

.. code-block::

    {
        "employees": {
            "office_worker": [
                {
                    "firstName": "John",
                    "lastName": "Doe"
                },
                {
                    "firstName": "Peter",
                    "lastName": "Jones"
                }
            ],
            "writer": {
                "firstName": "Anna",
                "lastName": "Smith"
            }
        }
    }


----

Convert a dict to json
------------------------

| The cricket dictionary below, with just key value pairs, can be dumped to a json string, then loaded as json.

.. code-block:: python

    import json

    cricket_dict = {
            "player": "Sobers",
            "average": "57.8"
        }

    cricket_jsonstr = json.dumps(cricket_dict, indent=4)
    cricket_json = json.loads(cricket_jsonstr)
    print(f'{cricket_json["player"]} averaged {cricket_json["average"]}')

| Each value is accessed using keys. e.g. ``cricket_json["player"]`` returns "Sobers".

.. code-block::

    Sobers averaged 57.8

----

Convert a nested dict to json
------------------------------

| The sportsman dictionary below, with 4 sport nested dictionaries, can be dumped to a json string, then loaded as json.

.. code-block:: python

    import json

    spt_dict = {'cricket':{'player':'Sobers','average':'57.8 runs per innings'},
    'AFL':{'player':'Locket','average':'4.84 goals per game'},
    'soccer':{'player':'Pele','average':'0.92 goals per game'},
    'basketball':{'player':'Bryant','average':'25.0 points per game'}}

    spt_jsonstr = json.dumps(spt_dict, indent=4)
    spt_json = json.loads(spt_jsonstr)
    for sport in spt_json:
            print(f'{spt_json[sport]["player"]} averaged {spt_json[sport]["average"]}')

| Each value is accessed using nested keys. e.g. ``spt_json[sport]["player"]`` returns "Sobers" when sport is "cricket".

.. code-block::

    Sobers averaged 57.8 runs per innings
    Locket averaged 4.84 goals per game
    Pele averaged 0.92 goals per game
    Bryant averaged 25.0 points per game

----

Convert a nested dict to json file
-----------------------------------

| The dictionary below, with nested dictionaries, can be dumped to a json string, j_str, then loaded as json, j_json.
| The json, j_json, can then be dumped to a json file.

.. code-block:: python

    import json

    emp_dict = {
        "employees": {
            "office_worker": [
                {"firstName": "John", "lastName": "Doe", "gender": "Male"},
                {"firstName": "Peter", "lastName": "Jones", "gender": "Male"},
            ],
            "writer": {"firstName": "Anna", "lastName": "Smith", "gender": "Female"},
        }
    }

    j_str = json.dumps(emp_dict, indent=4)
    j_json = json.loads(j_str)

    json_path = "files/convert_dict_json.json"
    with open(json_path, 'w') as f:
        json.dump(j_json, f, indent=4)

| The contents of the json file are below.
| The json string in the file looks just like the python dictionary.

.. code-block::

    {
        "employees": {
            "office_worker": [
                {
                    "firstName": "John",
                    "lastName": "Doe",
                    "gender": "Male"
                },
                {
                    "firstName": "Peter",
                    "lastName": "Jones",
                    "gender": "Male"
                }
            ],
            "writer": {
                "firstName": "Anna",
                "lastName": "Smith",
                "gender": "Female"
            }
        }
    }

----

.. admonition:: Tasks

    #. Write a definition to do the conversion from a python dictionary to a json file.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                Write a definition to do the conversion from a python dictionary to a json file.

                .. code-block:: python

                    import json


                    def dict_to_json_file(py_dict, json_file_path):
                        j_str = json.dumps(py_dict, indent=4)
                        j_json = json.loads(j_str)
                        with open(json_file_path, 'w') as f:
                            json.dump(j_json, f, indent=4)
                        return None


                    emp_dict = {
                        "employees": {
                            "office_worker": [
                                {"firstName": "John", "lastName": "Doe", "gender": "Male"},
                                {"firstName": "Peter", "lastName": "Jones", "gender": "Male"},
                            ],
                            "writer": {"firstName": "Anna", "lastName": "Smith", "gender": "Female"},
                        }
                    }

                    json_path = "files/convert_dict_json.json"

                    dict_to_json_file(emp_dict, json_path)

----

Load
----------------------------

| Use the load function to load a file to json.
| The full syntax is at: https://docs.python.org/3/library/json.html#json.load
| Use the simple syntax:

.. py:function:: json.load(textfile)

    :param textfile: a textfile containing a JSON document

    | Returns a json object from a file.

----

Loading a json file
------------------------

| Download the test csv file :download:`afl_premiers_counts.json <files/afl_premiers_counts.json>`
| The code below loads the json file and prints it.

.. code-block:: python

    import json

    json_path = "files/afl_premiers_counts.json"
    with open(json_path, "r") as f:
        json_data = json.load(f)
        print(json_data)

.. code-block::

    {'premiers': [{'Index': '0', 'Club': 'Essendon', 'Years': '1897-present', 'Premierships Total': '16', 'Premierships Season(s)': '1897, 1901, 1911, 1912, 1923, 1924, 1942, 1946, 1949, 1950, 1962, 1965, 1984, 1985, 1993, 2000', 'Runners-up Total': '14', 'Runners-up Season(s)': '1898, 1902, 1908, 1941, 1943, 1947, 1948, 1951, 1957, 1959, 1968, 1983, 1990, 2001'},...]}

----

Printing specific keys
------------------------

| The code below loads the json file and prints specific keys.
| The main key to the json file is "premiers".
| This could be obtained using ``j_key = list(json_data.keys())[0]``.
| The code below prints the names of clubs with 15 or more premierships (up to 2022)
| Note that the json values are strings and numbers as strings need to be converted to ints as in: ``if int(entry["Premierships Total"]) > 9:``

.. code-block:: python

    import json

    json_path = "files/afl_premiers_counts.json"
    with open(json_path, "r") as f:
        json_data = json.load(f)

        for entry in json_data["premiers"]:
            if int(entry["Premierships Total"]) >= 15:
                print(f'{entry["Club"]} {entry["Premierships Total"]}')

.. code-block::

    Essendon 16
    Carlton 16
    Collingwood 15

----

Dump
------------------

| Use the dump method to save a json object, including a dictionary, to a file.
| The full syntax is at: https://docs.python.org/3/library/json.html#json.dump
| Use the simple syntax:

.. py:function:: json.dump(json)

    :param json: a JSON object

    | Save a json object to a file

| Use the syntax below for pretty printing:

.. py:function:: json.dump(json, indent=4)

    :param json: a JSON object
    :param indent: the number of spaces to indent

    | Save a json object to a file using indenting.

----

dump json data to a file
--------------------------

| The code below does the same processing as a previous example, but dumps the json to a file.

.. code-block:: python

    import json

    emp_str = """
    {
        "employees": {
            "office_worker": [
                {"firstName": "John", "lastName": "Doe", "gender": "Male"},
                {"firstName": "Peter", "lastName": "Jones", "gender": "Male"}
            ],
            "writer": {"firstName": "Anna", "lastName": "Smith", "gender": "Female"}
        }
    }
    """

    # convert to json object
    json_dict = json.loads(emp_str)
    # iterate over list of office workers
    for emp in json_dict["employees"]["office_worker"]:
        del emp["gender"]
    # delete key for writer
    del json_dict["employees"]["writer"]["gender"]

    json_path = "files/employees_names.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_dict, f, indent=4)


| The file, employees2.json, contents are shown below.

.. code-block::

    {
        "employees": {
            "office_worker": [
                {
                    "firstName": "John",
                    "lastName": "Doe"
                },
                {
                    "firstName": "Peter",
                    "lastName": "Jones"
                }
            ],
            "writer": {
                "firstName": "Anna",
                "lastName": "Smith"
            }
        }
    }

----

dump json processed file data to a file
----------------------------------------

| The code below loads a json file, processes it and dumps the json to a file.
| ``data_list = []`` holds the dictionaries for each entry that meet the criteria: ``if int(entry["Premierships Total"]) >=13:``.
| ``keys_premiers = ["Club", "Premierships Total"]`` is used to store the dictionary keys that will be kept.
| ``entry_dict = {key: entry[key] for key in keys_premiers}`` builds the dictionary using just the chosen keys in the list: keys_premiers.
| ``data = {mainkey: data_list}`` makes the json data.

.. code-block:: python

    import json

    json_path = "files/afl_premiers_counts.json"
    json_path2 = "files/afl_premiers_top.json"

    data_list = []
    keys_to_keep = ["Club", "Premierships Total"]
    mainkey = "premiers"
    with open(json_path, encoding='utf-8') as f:
        json_data = json.load(f)
        # append data
        for entry in json_data[mainkey]:
            if int(entry["Premierships Total"]) >=13:
                entry_dict = {key: entry[key] for key in keys_to_keep}
                data_list.append(entry_dict)

    data = {mainkey: data_list}
    # Open a json writer, and use the json.dumps() function to dump data
    with open(json_path2, 'w', encoding='utf-8') as f2:
        json.dump(data, f2, indent=4)



| The file, afl_premiers_top.json, contents are shown below.

.. code-block::

    {
        "premiers": [
            {
                "Club": "Collingwood",
                "Premierships Total": "16"
            },
            {
                "Club": "Essendon",
                "Premierships Total": "16"
            },
            {
                "Club": "Carlton",
                "Premierships Total": "16"
            },
            {
                "Club": "Richmond",
                "Premierships Total": "13"
            },
            {
                "Club": "Hawthorn",
                "Premierships Total": "13"
            },
            {
                "Club": "Melbourne",
                "Premierships Total": "13"
            }
        ]
    }

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`json_files_examples.py <files/json_files_examples.py>`

Example 1: Python to JSON text and back
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    student = {"name": "Ava", "year": 8, "subjects": ["Maths", "Science"], "captain": False, "locker": None}

    text = json.dumps(student)
    print(text)
    print(type(text))

    back = json.loads(text)
    print(back["subjects"][1])
    print(type(back))

**Output:**

.. code-block:: text

    {"name": "Ava", "year": 8, "subjects": ["Maths", "Science"], "captain": false, "locker": null}
    <class 'str'>
    Science
    <class 'dict'>


Example 2: Pretty printing
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    pet = {"name": "Rex", "tricks": ["sit", "roll"], "age": 4}
    print(json.dumps(pet, indent=4, sort_keys=True))

**Output:**

.. code-block:: text

    {
        "age": 4,
        "name": "Rex",
        "tricks": [
            "sit",
            "roll"
        ]
    }


Example 3: Reading the months file
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    with open("files/months.json", "r") as f:
        data = json.load(f)

    months = data["months"]
    print(len(months), "months")
    print(months[0])
    print([m["Abbr"] for m in months if m["Month"].startswith("J")])

**Output:**

.. code-block:: text

    12 months
    {'Month': 'January', 'Abbr': 'Jan', 'Numeric': '1'}
    ['Jan', 'Jun', 'Jul']


Example 4: Reaching into nested JSON
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    with open("files/employees.json", "r") as f:
        data = json.load(f)

    workers = data["employees"]["office_worker"]
    for w in workers:
        print(w["firstName"], w["lastName"])

    writer = data["employees"]["writer"]
    print("Writer:", writer["firstName"])

**Output:**

.. code-block:: text

    John Doe
    Peter Jones
    Writer: Anna


Example 5: Saving a high score table
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    scores = [{"name": "Ava", "score": 420}, {"name": "Ben", "score": 380}]

    with open("files/scores.json", "w") as f:
        json.dump(scores, f, indent=4)

    with open("files/scores.json", "r") as f:
        loaded = json.load(f)

    loaded.append({"name": "Cara", "score": 450})
    loaded.sort(key=lambda s: s["score"], reverse=True)
    for rank, s in enumerate(loaded, 1):
        print(rank, s["name"], s["score"])

**Output:**

.. code-block:: text

    1 Cara 450
    2 Ava 420
    3 Ben 380


Example 6: What changes in the round trip
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    original = {1: "one", "point": (3, 4), "ok": True}
    back = json.loads(json.dumps(original))
    print(original)
    print(back)

**Output:**

.. code-block:: text

    {1: 'one', 'point': (3, 4), 'ok': True}
    {'1': 'one', 'point': [3, 4], 'ok': True}


Example 7: Handling bad JSON
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    for text in ['{"a": 1}', "{'a': 1}", '[1, 2, 3,]']:
        try:
            print(json.loads(text))
        except json.JSONDecodeError as error:
            print("Invalid JSON:", text, "->", error.msg)

**Output:**

.. code-block:: text

    {'a': 1}
    Invalid JSON: {'a': 1} -> Expecting property name enclosed in double quotes
    Invalid JSON: [1, 2, 3,] -> Illegal trailing comma before end of array


Example 8: Settings file with defaults
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json

    defaults = {"volume": 5, "theme": "light"}

    try:
        with open("files/settings.json") as f:
            settings = json.load(f)
    except FileNotFoundError:
        settings = defaults.copy()

    settings["theme"] = "dark"
    with open("files/settings.json", "w") as f:
        json.dump(settings, f, indent=2)

    with open("files/settings.json") as f:
        print(f.read())

**Output:**

.. code-block:: text

    {
      "volume": 5,
      "theme": "dark"
    }


.. admonition:: Common mistakes
    :class: warning

    - Mixing up ``load``/``loads`` and ``dump``/``dumps``: the **s** versions work with strings, not files.
    - Using single quotes in JSON text. JSON needs double quotes.
    - Forgetting ``json.load()`` gives a dictionary or list, so you need keys and indexes to reach the data.
    - Opening the file with ``"r"`` when calling ``json.dump()``; it needs ``"w"``.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    import json

    # Python dict to a JSON string
    text = json.@@dumps@@(data)

    # JSON string to Python
    data = json.@@loads@@(text)

    # Save to a file, nicely spaced
    with open("files/out.json", @@"w"@@) as f:
        json.@@dump@@(data, f, @@indent@@=4)

    # Read from a file
    with open("files/out.json", "r") as f:
        data = json.@@load@@(f)

.. fillin::

    data = {"team": "Hawks", "players": [{"name": "Ava", "goals": 3}, {"name": "Ben", "goals": 1}]}
    print(data["team"])                    # @@Hawks@@
    print(len(data["players"]))            # @@2@@
    print(data["players"][1]["name"])      # @@Ben@@
    print(data["players"][0]["goals"])     # @@3@@

.. fillin::

    # Write the Python value each JSON value becomes
    # true    ->  @@True@@
    # null    ->  @@None@@
    # [1, 2]  ->  a @@list@@
    # {"a":1} ->  a @@dict@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to add a new month to the JSON file.
    :show-code:

    import json
    with open("files/months.json", @@"r"@@) as f:
        data = json.@@load@@(f)
    data["months"].@@append@@({"Month": "Bonus", "Abbr": "Bon", "Numeric": "13"})
    with open("files/months_new.json", "w") as f:
        json.@@dump@@(data, f, indent=4)
    print(@@len@@(data["months"]))

Code ordering
~~~~~~~~~~~~~

**Example 1:** Load a JSON file and print each month name.

.. ordering::

    import json
    with open("files/months.json", "r") as f:
        data = json.load(f)
    for month in data["months"]:
        print(month["Month"])

----

**Example 2:** Save a dictionary as a JSON file.

.. ordering::

    import json
    pet = {"name": "Rex", "age": 4}
    with open("files/pet.json", "w") as f:
        json.dump(pet, f, indent=4)

Extra multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        Which function turns a JSON **string** into a Python object?

        [x] ``json.loads()`` | Correct!
        [ ] ``json.load()`` | Incorrect. load() reads from a file.
        [ ] ``json.dumps()`` | Incorrect. dumps() goes the other way.
        [ ] ``json.dump()`` | Incorrect.


    .. multichoice::

        Which function writes a Python object to a JSON **file**?

        [x] ``json.dump()`` | Correct!
        [ ] ``json.dumps()`` | Incorrect. dumps() makes a string.
        [ ] ``json.load()`` | Incorrect.
        [ ] ``json.write()`` | Incorrect. There is no json.write().


    .. multichoice::

        What does JSON ``null`` become in Python?

        [x] None | Correct!
        [ ] 0 | Incorrect.
        [ ] "" | Incorrect.
        [ ] False | Incorrect.


    .. multichoice::

        Which is valid JSON?

        [x] ``{"name": "Ava"}`` | Correct!
        [ ] ``{'name': 'Ava'}`` | Incorrect. JSON needs double quotes.
        [ ] ``{name: "Ava"}`` | Incorrect. Keys need quotes.
        [ ] ``{"name": "Ava",}`` | Incorrect. No trailing commas.


    .. multichoice::

        What does ``indent=4`` do in ``json.dumps(data, indent=4)``?

        [x] Spreads the JSON over several lines so it is easy to read | Correct!
        [ ] Keeps only 4 items | Incorrect.
        [ ] Rounds numbers to 4 places | Incorrect.
        [ ] Adds 4 blank lines | Incorrect.


    .. multichoice::

        ``data = {"pets": [{"name": "Rex"}]}``. How do you get "Rex"?

        [x] ``data["pets"][0]["name"]`` | Correct!
        [ ] ``data["name"]`` | Incorrect. name is inside the list.
        [ ] ``data["pets"]["name"]`` | Incorrect. pets is a list, so it needs an index.
        [ ] ``data[0]["name"]`` | Incorrect. data is a dictionary.


    .. multichoice::

        A tuple ``(3, 4)`` is saved with ``json.dump`` and loaded back. What is it now?

        [x] A list [3, 4] | Correct! JSON has arrays, which become lists.
        [ ] A tuple (3, 4) | Incorrect.
        [ ] A string "(3, 4)" | Incorrect.
        [ ] An error | Incorrect.


    .. multichoice::

        What error does ``json.loads("{'a': 1}")`` raise?

        [x] json.JSONDecodeError | Correct! Single quotes are not valid JSON.
        [ ] KeyError | Incorrect.
        [ ] TypeError | Incorrect.
        [ ] No error | Incorrect.
