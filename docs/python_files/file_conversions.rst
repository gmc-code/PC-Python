==========================
File conversions
==========================

| For json formatting and conversions see: https://jsonformatter.org/
| For xml formatting and conversion see: https://jsonformatter.org/xml-formatter

Syntax Summary
--------------

.. list-table:: Which tools convert what
    :widths: 22 40 38
    :header-rows: 1

    *   - **Conversion**
        - **Read with**
        - **Write with**
    *   - csv → json
        - ``csv.DictReader(f)`` gives a dict per row
        - ``json.dump({"key": rows}, f, indent=4)``
    *   - json → csv
        - ``json.load(f)`` then the list of dicts
        - ``csv.DictWriter(f, fieldnames=...)``
    *   - xml → json
        - ``ET.parse()`` (or ``xmltodict.parse(text)``)
        - ``json.dump(...)``
    *   - json → xml
        - ``json.load(f)``
        - ``ET.SubElement`` (or ``xmltodict.unparse(d, pretty=True)``)
    *   - csv → xml
        - ``csv.DictReader(f)``
        - one element per row, one child per column

.. code-block:: python

    import csv, json

    # csv -> json
    with open("files/months.csv", newline="") as f:
        rows = list(csv.DictReader(f))                 # [{'Month': 'January', ...}, ...]
    with open("files/months2.json", "w") as f:
        json.dump({"months": rows}, f, indent=4)

    # json -> csv
    with open("files/months.json") as f:
        rows = json.load(f)["months"]
    with open("files/months2.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

.. list-table:: Comparing the formats
    :widths: 16 28 28 28
    :header-rows: 1

    *   -
        - **csv**
        - **json**
        - **xml**
    *   - Shape
        - a flat table of rows and columns
        - nested objects ``{}`` and arrays ``[]``
        - nested elements ``<tag>...</tag>``
    *   - Types
        - everything is text
        - strings, numbers, true/false, null
        - everything is text
    *   - Size
        - smallest
        - medium
        - largest (opening and closing tags)
    *   - Good for
        - spreadsheets, simple data
        - web APIs, settings, nested data
        - documents, older systems, data with attributes

.. admonition:: The common middle step
    :class: tip

    Every conversion goes through Python data: **file → Python list/dict → file**.
    A **list of dictionaries** (one dictionary per row, the same keys in each) is the easiest shape to move between all three formats.

----

Files for csv ⇔ json
------------------------

| Download the csv file :download:`months.csv <files/months.csv>`
| Download the json file :download:`months.json <files/months.json>`

----

json file to csv file
-----------------------

| json is flexible in its structure.
| Each particular json file structure will have a different conversion to csv.
| The json structure below is based on a simplified structure as ``{mainkey:[dictionaries]}``.
| The months json follows that structure.
| Each object in the array will become a row in csv.

.. code::

    {"months":
    [{"Month":"January","Abbr":"Jan","Numeric":"1"},
    ...
    {"Month":"December","Abbr":"Dec","Numeric":"12"}]
    }

| csv file contents

.. code::

    Month,Abbr,Numeric
    January,Jan,1
    ...
    December,Dec,12


| Some parts of the code need some explanation:

| ``j_key = list(json_data.keys())[0]`` gets the key: "months".
| ``json_data.keys()`` return a dict object with the key.
| ``list(json_data.keys())`` converts the dict object to a list.
| ``list(json_data.keys())[0]`` gives the key value "months" which will be needed to get the fieldnames for the csv DictWriter.

| ``fieldnames = list(json_data[j_key][0].keys())`` gets the fieldnames for the csv DictWriter, where j_key is "months".
| ``json_data[j_key]`` gives the array of dictionaries, one for each month. These are listed below in the [].
| ``json_data[j_key][0]`` gives the first month dictionary: {"Month":"January","Abbr":"Jan","Numeric":"1"}.
| ``json_data[j_key][0].keys()`` gives a dict keys object.
| ``list(json_data[j_key][0].keys())`` converts the dict keys object into a list.

| The dictionary elements of the json array are iterated over by: ``for row in json_data[j_key]``, where j_key is "months".

.. code-block:: python

    import json
    import csv

    json_path = "files/months.json"
    csv_path = "files/months2.csv"

    with open(json_path, "r") as f:
        json_data = json.load(f)

        j_key = list(json_data.keys())[0]
        fieldnames = list(json_data[j_key][0].keys())

        with open(csv_path, 'w', newline='') as new_file:
            csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames)
            csv_writer.writeheader()
            for row in json_data[j_key]:
                csv_writer.writerow(row)


----


.. admonition:: Tasks

    #. Write a definition to do the conversion from a json file to a csv file.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                Write a definition to do the conversion from a json file to a csv file.

                .. code-block:: python

                    import json
                    import csv


                    def json_to_csv_file(json_file_path, csv_file_path):
                        with open(json_file_path, "r") as f:
                            json_data = json.load(f)

                            j_key = list(json_data.keys())[0]
                            fieldnames = list(json_data[j_key][0].keys())

                            with open(csv_file_path, "w", newline="") as new_file:
                                csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames)
                                csv_writer.writeheader()
                                for row in json_data[j_key]:
                                    csv_writer.writerow(row)


                    json_path = "files/months.json"
                    csv_path = "files/months.csv"

                    json_to_csv_file(json_path, csv_path)


----

csv file to json file
---------------------------

| See: https://pythonexamples.org/python-csv-to-json/
| The csv needs a header row.
| The json will take the form of a python dictionary: ``json_dict = {json_mainkey: json_array}``
| The csv.DictReader will be used to append each row of the csv to an array, ``json_array``.


.. code-block:: python

    import csv
    import json


    csv_path = "files/months.csv"
    json_path = "files/months2.json"
    json_mainkey = "months"
    json_array = []
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            json_array.append(row)

    json_dict = {json_mainkey: json_array}
    with open(json_path, 'w', encoding='utf-8') as jsonf:
        json_str= json.dumps(json_dict, indent=4)
        jsonf.write(json_str)

----


.. admonition:: Tasks

    #. Write a definition to do the conversion from a csv file to a json file.

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                Write a definition to do the conversion from a csv file to a json file.

                .. code-block:: python

                    import csv
                    import json


                    def csv_to_json_file(csv_file_path, json_file_path, json_mainkey):
                        json_array = []
                        with open(csv_file_path, 'r', newline='') as csv_file:
                            csv_reader = csv.DictReader(csv_file)
                            for row in csv_reader:
                                json_array.append(row)

                        json_dict = {json_mainkey: json_array}
                        with open(json_file_path, 'w', encoding='utf-8') as jsonf:
                            json_str= json.dumps(json_dict, indent=4)
                            jsonf.write(json_str)


                    csv_path = "files/months.csv"
                    json_path = "files/months.json"
                    json_mainkey = "months"
                    csv_to_json_file(csv_path, json_path, json_mainkey)

----

Files for xml ⇔ json
------------------------

| Download the months csv file :download:`employees.xml <files/employees.xml>`
| Download the months json file :download:`employees.json <files/employees.json>`

----

Module for xml conversions
----------------------------

| ``pip install xmltodict`` from the terminal first so that file conversions involving xml can be done.
| See: https://pypi.org/project/xmltodict/

----

xml file to json file
--------------------------

| The function ``xml_to_json_file(xml_file_path, json_file_path)`` takes a path to an xml file and a path to a json file.
| There are two conversion steps: convert an xml string to a dictionary via ``py_dict = xmltodict.parse(xml_str)``.
| Then from a dictionary to a json file via ``json.dump(py_dict, f, indent=4)``.

.. code-block:: python

    import json
    import xmltodict


    def xml_to_json_file(xml_file_path, json_file_path):
        with open(xml_file_path) as f:
            xml_str = f.read()
        py_dict = xmltodict.parse(xml_str)
        with open(json_file_path, 'w') as f:
            json.dump(py_dict, f, indent=4)


    xml_file_path = "files/employees.xml"
    json_file_path = "files/convert_xml_to_json.json"

    xml_to_json_file(xml_file_path, json_file_path)

----

json file to xml file
-----------------------

| xmltodict needs to construct the JSON with the very first key as the root XML tag.
| This means that there should only be a single JSON key at the root level of data.

| The function ``json_to_xml_file(json_file_path, xml_file_path)`` takes a path to a json file and a path to an xml file.
| The line ``xml_str = xmltodict.unparse(json_data, pretty=True)`` converts the json as a dictionary to an xml string.

.. code-block:: python

    import json
    import xmltodict

    def json_to_xml_file(json_file_path, xml_file_path):
        with open(json_file_path, "r") as f:
            json_dict = json.load(f)
            xml_str = xmltodict.unparse(json_dict, pretty=True)
        with open(xml_file_path, "w") as f2:
            f2.write(xml_str)


    json_file_path = "files/employees.json"
    xml_file_path = "files/convert_json_to_xml.xml"

    json_to_xml_file(json_file_path, xml_file_path)

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`file_conversions_examples.py <files/file_conversions_examples.py>`

Example 1: csv to json, with numbers converted
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| csv values are always strings. Convert number columns before saving as JSON so they become real numbers.

.. code-block:: python

    import csv
    import json

    with open("files/months.csv", "r", newline="") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        row["Numeric"] = int(row["Numeric"])

    with open("files/months_numbers.json", "w") as f:
        json.dump({"months": rows}, f, indent=4)

    with open("files/months_numbers.json") as f:
        print(f.read()[:140])

**Output:**

.. code-block:: text

    {
        "months": [
            {
                "Month": "January",
                "Abbr": "Jan",
                "Numeric": 1
            },
            {
           


Example 2: json to csv with chosen columns
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv
    import json

    with open("files/months.json", "r") as f:
        months = json.load(f)["months"]

    with open("files/month_abbr.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Abbr", "Numeric"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(months)

    with open("files/month_abbr.csv") as f:
        print("".join(f.readlines()[:4]))

**Output:**

.. code-block:: text

    Abbr,Numeric
    Jan,1
    Feb,2
    Mar,3


Example 3: xml to json using ElementTree
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| This version uses only the built-in ``xml`` module, so nothing needs to be installed.

.. code-block:: python

    import json
    import xml.etree.ElementTree as ET

    root = ET.parse("files/employees.xml").getroot()

    people = []
    for person in root:
        record = {"role": person.tag}
        for field in person:
            record[field.tag] = field.text
        people.append(record)

    print(json.dumps({"employees": people}, indent=2))

**Output:**

.. code-block:: text

    {
      "employees": [
        {
          "role": "office_worker",
          "firstName": "John",
          "lastName": "Doe",
          "gender": "Male"
        },
        {
          "role": "office_worker",
          "firstName": "Peter",
          "lastName": "Jones",
          "gender": "Male"
        },
        {
          "role": "writer",
          "firstName": "Anna",
          "lastName": "Smith",
          "gender": "Female"
        }
      ]
    }


Example 4: json to xml using ElementTree
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import json
    import xml.etree.ElementTree as ET

    with open("files/months.json") as f:
        months = json.load(f)["months"]

    root = ET.Element("months")
    for m in months[:2]:
        month_elem = ET.SubElement(root, "month")
        for key, value in m.items():
            ET.SubElement(month_elem, key).text = str(value)

    ET.indent(root)
    print(ET.tostring(root, encoding="unicode"))

**Output:**

.. code-block:: text

    <months>
      <month>
        <Month>January</Month>
        <Abbr>Jan</Abbr>
        <Numeric>1</Numeric>
      </month>
      <month>
        <Month>February</Month>
        <Abbr>Feb</Abbr>
        <Numeric>2</Numeric>
      </month>
    </months>


Example 5: csv to xml
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv
    import xml.etree.ElementTree as ET

    root = ET.Element("premiers")
    with open("files/afl_premiers_2000s.csv", newline="") as f:
        for row in list(csv.DictReader(f))[:2]:
            season = ET.SubElement(root, "season", year=row["Year"])
            ET.SubElement(season, "winner").text = row["Premiership team"]
            ET.SubElement(season, "runner_up").text = row["Runner-up"]

    ET.indent(root)
    print(ET.tostring(root, encoding="unicode"))

**Output:**

.. code-block:: text

    <premiers>
      <season year="2024">
        <winner>Brisbane Lions</winner>
        <runner_up>South Melbourne/Sydney</runner_up>
      </season>
      <season year="2023">
        <winner>Collingwood</winner>
        <runner_up>Brisbane Lions</runner_up>
      </season>
    </premiers>


Example 6: Checking a round trip
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| Convert csv → json → csv and check nothing was lost.

.. code-block:: python

    import csv
    import json

    with open("files/months.csv", newline="") as f:
        original = list(csv.DictReader(f))

    text = json.dumps({"months": original})
    back = json.loads(text)["months"]

    print("Same data after the round trip:", original == back)
    print(len(back), "rows,", list(back[0].keys()))

**Output:**

.. code-block:: text

    Same data after the round trip: True
    12 rows, ['Month', 'Abbr', 'Numeric']


.. admonition:: Common mistakes
    :class: warning

    - Forgetting that csv only stores text, so numbers come back as strings.
    - Nested JSON (lists inside dictionaries inside lists) does not fit a flat csv table without extra work.
    - Using ``list(data.keys())[0]`` assumes the JSON has only one main key. Check the structure first.
    - xmltodict is not built in: run ``pip install xmltodict`` before using it.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    import csv
    import json

    # csv -> list of dictionaries
    with open("files/months.csv", newline="") as f:
        rows = list(csv.@@DictReader@@(f))

    # list of dictionaries -> json file
    with open("files/months2.json", "w") as f:
        json.@@dump@@({"months": rows}, f, indent=4)

    # json file -> csv file
    with open("files/months2.json") as f:
        rows = json.@@load@@(f)["months"]
    with open("files/months3.csv", "w", newline="") as f:
        writer = csv.@@DictWriter@@(f, fieldnames=rows[0].keys())
        writer.@@writeheader@@()
        writer.writerows(rows)

.. fillin::

    # Which format? csv, json or xml
    # Stores data in rows and columns separated by commas      @@csv@@
    # Uses <tags> with opening and closing parts               @@xml@@
    # Uses {} objects and [] arrays, common for web APIs       @@json@@
    # Can store true, false and null values                    @@json@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to convert the months csv file to JSON.
    :show-code:

    import csv
    import @@json@@
    with open("files/months.csv", "r", newline="") as f:
        rows = @@list@@(csv.DictReader(f))
    with open("files/months2.json", @@"w"@@) as f:
        json.@@dump@@({"months": rows}, f, @@indent@@=4)

Code ordering
~~~~~~~~~~~~~

**Example 1:** Convert a JSON file to a csv file.

.. ordering::

    import csv
    import json
    with open("files/months.json", "r") as f:
        rows = json.load(f)["months"]
    with open("files/months2.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

Extra multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        What Python shape is easiest to convert between csv, json and xml?

        [x] A list of dictionaries with the same keys | Correct!
        [ ] A single string | Incorrect.
        [ ] A set | Incorrect.
        [ ] A tuple of numbers | Incorrect.


    .. multichoice::

        After converting csv to json with ``DictReader``, what type are the number values?

        [x] Strings | Correct! csv stores everything as text unless you convert it.
        [ ] Integers | Incorrect.
        [ ] Floats | Incorrect.
        [ ] Booleans | Incorrect.


    .. multichoice::

        Which csv tool writes a list of dictionaries?

        [x] ``csv.DictWriter`` | Correct!
        [ ] ``csv.reader`` | Incorrect.
        [ ] ``csv.DictReader`` | Incorrect. That reads.
        [ ] ``json.dump`` | Incorrect. That writes JSON.


    .. multichoice::

        Which format is usually the largest for the same data?

        [x] xml | Correct! Every value needs an opening and closing tag.
        [ ] csv | Incorrect. csv is usually the smallest.
        [ ] json | Incorrect.
        [ ] They are always the same size | Incorrect.


    .. multichoice::

        Which format can store nested data most naturally for a web API?

        [x] json | Correct!
        [ ] csv | Incorrect. csv is a flat table.
        [ ] txt | Incorrect.
        [ ] None of them | Incorrect.


    .. multichoice::

        What must you do before using ``xmltodict``?

        [x] Install it with pip install xmltodict | Correct! It is not part of standard Python.
        [ ] Nothing, it is built in | Incorrect.
        [ ] Import json first | Incorrect.
        [ ] Convert the file to csv | Incorrect.


    .. multichoice::

        What does ``extrasaction="ignore"`` do in ``csv.DictWriter``?

        [x] Leaves out dictionary keys that are not in fieldnames | Correct!
        [ ] Ignores the header row | Incorrect.
        [ ] Ignores empty rows | Incorrect.
        [ ] Ignores errors when opening the file | Incorrect.
