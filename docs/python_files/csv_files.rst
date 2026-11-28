==========================
csv files
==========================

| See: https://docs.python.org/3/library/csv.html
| Corey Schafer video See: https://www.youtube.com/watch?v=q5uM4VKywbA&list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7&index=15
| Socratica video See: https://www.youtube.com/watch?v=Xi52tx6phRU&list=RDCMUCW6TXMZ5Pq6yL6_k5NZ2e0Q&index=1

| csv files are comma separated files. 
| Data is separated or delimited within the same line by a comma.
| csv files are not restricted to using commas as delimiters. Other delimiters are also used, such as tabs.

| csv files are useful as tables of values with headers for each column.

Syntax Summary
--------------

.. code-block:: python

    import csv

    # Read rows as lists
    with open("files/months.csv", "r", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)          # skip (and keep) the header row
        for row in reader:             # row is a list of strings
            print(row[0])

    # Read rows as dictionaries
    with open("files/months.csv", "r", newline="") as f:
        for row in csv.DictReader(f):  # row is a dict keyed by the header
            print(row["Month"])

    # Write rows from lists
    with open("files/out.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Score"])
        writer.writerows([["Ava", 88], ["Ben", 72]])

    # Write rows from dictionaries
    with open("files/out.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Name", "Score"])
        writer.writeheader()
        writer.writerow({"Name": "Ava", "Score": 88})

.. list-table::
    :widths: 36 64
    :header-rows: 1

    *   - **Syntax**
        - **Meaning**
    *   - ``newline=""``
        - always use when opening csv files, so rows are not double-spaced on Windows
    *   - ``csv.reader(f)``
        - gives each row as a **list** of strings
    *   - ``csv.reader(f, delimiter="\t")``
        - reads tab-separated files
    *   - ``next(reader)``
        - gets the next row (used to read or skip the header)
    *   - ``list(reader)``
        - all remaining rows as a list of lists
    *   - ``csv.DictReader(f)``
        - each row as a **dictionary** using the header row as keys
    *   - ``csv.writer(f)``
        - makes a writer object
    *   - ``writer.writerow(list)``
        - writes one row
    *   - ``writer.writerows(list_of_lists)``
        - writes many rows
    *   - ``csv.DictWriter(f, fieldnames=[...])``
        - writes dictionaries; ``fieldnames`` sets the column order
    *   - ``writer.writeheader()``
        - writes the fieldnames as the first row
    *   - ``int(row[2])`` / ``float(row["x"])``
        - csv values are always **strings**; convert before doing maths

.. admonition:: CSV = comma-separated values
    :class: tip

    A csv file is plain text. Each line is a row, and commas separate the columns.
    The first row is usually a **header** that names the columns. Values containing commas are wrapped in quotes,
    and the ``csv`` module handles that for you, which is why it is better than ``line.split(",")``.

----

Header rows
------------------

| csv files may have a header row that names each column.
| In the csv snippet below, the first row a header row.

.. code-block::

    Month,Abbr,Numeric
    January,Jan,1
    ...

----

Opening files: newline=''
---------------------------

| If ``newline=''`` is not specified, newlines embedded inside quoted fields will not be interpreted correctly, and on platforms that use \\r\\n line endings on write an extra \\r will be added. 
| It should always be safe to specify ``newline=''``, since the csv module does its own (universal) newline handling.

----

csv.reader
-------------

| Use the ``csv.reader`` function to read a csv file.

Syntax:

.. py:function:: csv.reader(f, dialect='excel', **fmtparams)

    :param f: a string for the file path to the csv file from the current directory.
    :param dialect: Use a set of parameters specific to a particular CSV dialect; Defaults to excel; one of ['excel', 'excel-tab', 'unix']
    :param fmtparams: optional fmtparams keyword arguments can be given to override individual formatting parameters in the current dialect.

    | Return a reader object which is an iterable that behaves like a generator allowing iteration over lines in the given f.
    | Each row read from the csv file is returned as a list of strings. 
    | No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified
    | (in which case unquoted fields are transformed into floats).
    | For fmtparams see: https://docs.python.org/3/library/csv.html#dialects-and-formatting-parameters'

----

Reading files
--------------------

| Download the csv file :download:`months.csv <files/months.csv>`

| The code below opens a csv file and uses a for loop to iterate over each row of the csv_reader object.
| Each row is a list of the comma separated values.
| newline='' is recommended to avoid incorrect line endings.

.. code-block:: python
    
    import csv

    csv_path = 'files/months.csv'
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.reader(csv_file)
        for row in csv_reader:
            print(row)

.. code-block::

    ['Month,Abbr,Numeric']
    ['January,Jan,1']
    ['February,Feb,2']
    ...
    ['December,Dec,12']

----

Reading files with non comma delimiter
----------------------------------------------

| Download the csv file :download:`months_tabbed.csv <files/months_tabbed.csv>`

.. code-block::

    Month	Abbr	Numeric
    January	Jan	1
    February	Feb	2
    ...
    December	Dec	12


| The code below opens a csv file and uses a for loop to iterate over each row of the csv_reader object.
| Each row is a list of the **tab** separated values from the file.
| ``csv_reader = csv.reader(csv_file, delimiter="\t")`` uses the delimiter argument since the csv file used is tab delimited.
| newline='' is recommended to avoid incorrect line endings.

.. code-block:: python
    
    import csv

    csv_path = 'files/months_tabbed.csv'
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter="\t")
        for row in csv_reader:
            print(row)

.. code-block::

    ['Month,Abbr,Numeric']
    ['January,Jan,1']
    ['February,Feb,2']
    ...
    ['December,Dec,12']

----

next function
-------------

| The next() function returns the next item in an iterator.

| Syntax:

.. py:function:: next(iterable, default)

    :param iterable:  An iterable object.
    :param default:  Optional. An default value to return if the iterable has reached its end.

    | The next() function returns the next item in an iterator.

| In the code below, next is used to return the first row in a csv reader object in order to skip it.

----

Using an index with the row lists
-----------------------------------

| The code below just prints the part of each row that has an index of 1.
| Use ``next(csv_reader)`` to skip the first row which has the headings: "Month,Abbr,Numeric".

.. code-block:: python
    
    import csv

    csv_path = 'files/months.csv'
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.reader(csv_file)
        next(csv_reader)
        for row in csv_reader:
            print(row[1], end=", ")

.. code-block::

    Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec, 


----

Padded strings
------------------

| The code below spaces out the csv data as in a manual table format.

.. code-block::

    |  Month         |  Abbr          |  Numeric       |
    |  January       |  Jan           |  1             |
    |  February      |  Feb           |  2             |
    ...
    |  December      |  Dec           |  12            |


| The list comprehension, ``padded_row = [str(i).ljust(14) for i in row]``, builds a list which pads the strings with spaces on the right to reach 14 characters in length.
| The print statement uses the string join method to concatenate the padded list elements with pipes before and after each line.

.. code-block:: python
    
    import csv

    csv_path = 'files/months.csv'
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.reader(csv_file)
        for row in csv_reader:
            padded_row = [str(i).ljust(14) for i in row]
            print("|  " + '|  '.join(padded_row) + "|")

----

Reading a csv file to a list
----------------------------------

| The code below reads in the months csv file and appends each row to the list: data_list.

.. code-block:: python
    
    import csv

    csv_path = 'files/months.csv'
    data_list = []
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=",")
        for row in csv_reader:
            data_list.append(row)
    print(data_list)

| The printed data_list is below, showing each row of the csv file as a sublist in the list: data_list.

.. code-block:: 

    [
        ["Month", "Abbr", "Numeric"],
        ["January", "Jan", "1"],
        ["February", "Feb", "2"],
        ["March", "Mar", "3"],
        ["April", "Apr", "4"],
        ["May", "May", "5"],
        ["June", "Jun", "6"],
        ["July", "Jul", "7"],
        ["August", "Aug", "8"],
        ["September", "Sep", "9"],
        ["October", "Oct", "10"],
        ["November", "Nov", "11"],
        ["December", "Dec", "12"],
    ]


----

csv writer
------------------

| Use the ``csv.writer`` function to write to a csv file.

Syntax:

.. py:function:: csv.writer(f, dialect='excel', **fmtparams)

    :param f: a string for the file path to the csv file from the current directory.
    :param dialect: Use a set of parameters specific to a particular CSV dialect; Defaults to excel; one of ['excel', 'excel-tab', 'unix']
    :param fmtparams: optional fmtparams keyword arguments can be given to override individual formatting parameters in the current dialect.

    | Return a writer object responsible for converting the user's data into delimited strings on the given file-like object. 
    | Non-string data are stringified with str() before being written.
    | For **fmtparams** see: https://docs.python.org/3/library/csv.html#dialects-and-formatting-parameters


-----

Converting comma delimited to tab delimited files.
-------------------------------------------------------

| The code below converts a comma delimited csv file to tab delimited.
| ``delimiter="\t"`` is one of the optional fmtparams arguments that allows the delimiter to be set.

.. code-block:: python
    
    import csv

    csv_path = 'files/months.csv'
    csv_path2 = 'files/months_tabbed.csv'

    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.reader(csv_file)
        # next(csv_reader)
        with open(csv_path2, 'w', newline='') as new_csv_file:
            csv_writer = csv.writer(new_csv_file, delimiter="\t")
            for row in csv_reader:
                csv_writer.writerow(row)


| Before: 

.. code-block::

    Month,Abbr,Numeric
    January,Jan,1
    February,Feb,2
    ...
    December,Dec,12

| After:

.. code-block::

    Month	Abbr	Numeric
    January	Jan	1
    February	Feb	2
    ...
    December	Dec	12


-----

Saving a list of sublists to a csv file
-----------------------------------------------

| The code below saves a list to a csv file.
| The list represents data collected by the accelerometer on a microbit.
| The list is made up of sublists of 4 integers: a time value, x acceleration, y acceleration, z acceleration.

.. code-block:: python
    
    import csv

    data_list = [
        [87574, 208, 876, -12],
        [87677, 388, 900, 1992],
        [87780, -236, 540, -2040],
        [87884, 208, 1888, -1136],
        [87989, 560, 1284, 280],
        [88092, 1660, 1772, -1040],
    ]
    myheaders = ["time", "x", "y", "z"]
    filename = "files/microbit_data.csv"
    with open(filename, "w", newline="") as myfile:
        writer = csv.writer(myfile)
        writer.writerow(myheaders)
        writer.writerows(data_list)


----

DictReader
-----------------

| DictReader is preferred over the regular csv.reader
| See: https://docs.python.org/3/library/csv.html#csv.DictReader

Syntax:

.. py:class:: csv.DictReader(f, fieldnames=None, restkey=None, restval=None, dialect='excel', *args, **kwds)


    :param f: a string for the file path to the csv file from the current directory.
    :param fieldnames:  a sequence of keys that identify the order in which values in the dictionary passed to the writerow() method are written to file **f**.
    :param restval: specify the value to be written if the dictionary is missing a key in **fieldnames**. 
    :param dialect: Use a set of parameters specific to a particular CSV dialect; Defaults to excel; one of ['excel', 'excel-tab', 'unix']
    :param \*args, \*\*kwds: other optional or keyword arguments are passed to the underlying writer instance.

    | Create an object that operates like a regular reader but maps the information in each row to a dict whose keys are given by the optional fieldnames parameter.
    | The fieldnames parameter is a sequence. 
    | If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames.
    | The dictionary preserves their original ordering.
    | If a row has more fields than fieldnames, the remaining data is put in a list and stored with the fieldname specified by **restkey** (which defaults to None). 
    | If a non-blank row has fewer fields than fieldnames, the missing values are filled-in with the value of **restval** (which defaults to None).


----

DictReading files
--------------------

| Download the csv file :download:`months.csv <files/months.csv>`

| The code below uses DictReader, and so, produces a dictionary for each row.
| The first row, "Month,Abbr,Numeric", is used for the dictionary keys, so is not printed below.

.. code-block:: python
    
    import csv

    csv_path = 'files/months.csv'
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            print(row)

.. code-block::

    {'Month': 'January', 'Abbr': 'Jan', 'Numeric': '1'}
    {'Month': 'February', 'Abbr': 'Feb', 'Numeric': '2'}
    ...
    {"Month": "December", "Abbr": "Dec", "Numeric": "12"}

----

Using a key with the row dictionaries
--------------------------------------

| The code below just prints the part of each row that has a key of "Abbr".


.. code-block:: python
    
    import csv

    csv_path = 'files/months.csv'
    with open(csv_path, 'r', newline='') as csv_file:
        csv_reader = csv.DictReader
        (csv_file)
        
        for row in csv_reader:
            print(row["Abbr"], end=", ")

.. code-block::

    Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec, 


----

DictWriter
-----------------

| DictWriter is required after using DictReader.
| See: https://docs.python.org/3/library/csv.html#csv.DictWriter

Syntax:

.. py:class:: csv.DictWriter(f, fieldnames, restval='', extrasaction='raise', dialect='excel', *args, **kwds)

    :param f: a string for the file path to the csv file from the current directory.
    :param fieldnames:  a sequence of keys that identify the order in which values in the dictionary passed to the writerow() method are written to file **f**.
    :param restval: specify the value to be written if the dictionary is missing a key in **fieldnames**. 
    :param extrasaction: indicates what action to take if the dictionary passed to the writerow() method contains a key not found in fieldnames. If it is set to 'raise', the default value, a ValueError is raised. If it is set to 'ignore', extra values in the dictionary are ignored. 
    :param dialect: Use a set of parameters specific to a particular CSV dialect; Defaults to excel; one of ['excel', 'excel-tab', 'unix']
    :param \*args, \*\*kwds: other optional or keyword arguments are passed to the underlying writer instance.

    | Create an object which operates like a regular writer but maps dictionaries onto output rows. 

----

DictWriter.writeheader
--------------------------

| DictWriter.writeheader is used to write the dictionary keys to the first line of the new csv file.
| See: https://docs.python.org/3/library/csv.html#csv.DictWriter.writeheader

Syntax:

.. py:class:: DictWriter.writeheader()
    
    | Write a row with the field names (as specified in the constructor) to the writer's file object.
    | Return the return value of the csvwriter.writerow() call used internally.

----

DictWriter with fieldnames
--------------------------------------

| Download the csv file :download:`letter_frequency.csv <files/letter_frequency.csv>`

| The code below uses DictReader to write to a new csv file.
| Fieldnames need to be given to covert the dictionary rows to output for the writer.

.. code-block:: python
    
    import csv

    csv_path = 'files/letter_frequency.csv'
    csv_path2 = 'files/letter_frequency_tabbed.csv'

    with open(csv_path, 'r') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        with open(csv_path2, 'w', newline='') as new_file:
            fieldnames = ['letter', 'frequency']
            csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames, delimiter='\t')
            csv_writer.writeheader()
            for line in csv_reader:
                csv_writer.writerow(line)

.. code-block:: 

    letter	frequency
    A	0.08167
    B	0.01492
    ...
    Z	0.00074

----

DictWriter with selected fieldnames
--------------------------------------

| Download the csv file :download:`afl_premiers_2000s.csv <files/afl_premiers_2000s.csv>`

| The code below uses DictReader to write to a new csv file.
| Field names need to be given to covert the dictionary rows to output for the writer.

| The field names in the downloaded file are: "Index,Year,Premiership team,Runner-up"
| The code below uses dictionary comprehension, ``fieldnames_dict = {key: line[key] for key in fieldnames}``, on each row, to produce a new dictionary for writing to the new csv file.


.. code-block:: python
    
    import csv

    csv_path = 'files/afl_premiers_2000s.csv'
    csv_path2 = 'files/afl_premiers_2000s_tabbed.csv'

    with open(csv_path, 'r') as csv_file:
        csv_reader = csv.DictReader(csv_file)

        with open(csv_path2, 'w', newline='') as new_file:
            fieldnames = ["Year","Premiership team"]
            csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames, delimiter='\t')
            csv_writer.writeheader()
            for line in csv_reader:
                fieldnames_dict = {key: line[key] for key in fieldnames}
                csv_writer.writerow(fieldnames_dict)

.. code-block:: 

    Year	Premiership team
    2024	Brisbane Lions
    2023	Collingwood
    2022	Geelong Cats
    2021	Melbourne
    ...
    2000	Essendon

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`csv_files_examples.py <files/csv_files_examples.py>`

Example 1: Reading the header and the rows
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv

    with open("files/months.csv", "r", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)

    print("Header:", header)
    print("Number of rows:", len(rows))
    print("First row:", rows[0])
    print("Last month:", rows[-1][0])

**Output:**

.. code-block:: text

    Header: ['Month', 'Abbr', 'Numeric']
    Number of rows: 12
    First row: ['January', 'Jan', '1']
    Last month: December


Example 2: Filtering rows
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv

    with open("files/months.csv", "r", newline="") as f:
        reader = csv.DictReader(f)
        short = [row["Month"] for row in reader if len(row["Month"]) <= 5]
    print("Short month names:", short)

**Output:**

.. code-block:: text

    Short month names: ['March', 'April', 'May', 'June', 'July']


Example 3: Converting strings to numbers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv

    with open("files/letter_frequency.csv", "r", newline="") as f:
        reader = csv.DictReader(f)
        freq = {row["letter"]: float(row["frequency"]) for row in reader}

    top5 = sorted(freq, key=freq.get, reverse=True)[:5]
    print("Most common letters:", top5)
    print(f"E makes up {freq['E']:.1%} of English letters")

**Output:**

.. code-block:: text

    Most common letters: ['E', 'T', 'A', 'O', 'I']
    E makes up 12.7% of English letters


Example 4: Counting values in a column
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv

    counts = {}
    with open("files/afl_premiers_2000s.csv", "r", newline="") as f:
        for row in csv.DictReader(f):
            team = row["Premiership team"]
            counts[team] = counts.get(team, 0) + 1

    for team, n in sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]:
        print(f"{team:<20}{n}")

**Output:**

.. code-block:: text

    Brisbane Lions      4
    Geelong             4
    Hawthorn            4


Example 5: Writing a new csv file
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv

    results = [["Ava", 88], ["Ben", 72], ["Cara", 95]]

    with open("files/results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Score"])
        writer.writerows(results)

    with open("files/results.csv", "r") as f:
        print(f.read())

**Output:**

.. code-block:: text

    Name,Score
    Ava,88
    Ben,72
    Cara,95


Example 6: Values that contain commas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| The csv module adds quotes around values that contain commas, and removes them again when reading.

.. code-block:: python

    import csv

    with open("files/places.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Place", "State"])
        writer.writerow(["Melbourne, CBD", "VIC"])

    with open("files/places.csv", "r") as f:
        print(f.read())

    with open("files/places.csv", "r", newline="") as f:
        rows = list(csv.reader(f))
    print(rows[1])
    print("split(',') would give:", 'Melbourne, CBD,VIC'.split(","))

**Output:**

.. code-block:: text

    Place,State
    "Melbourne, CBD",VIC

    ['Melbourne, CBD', 'VIC']
    split(',') would give: ['Melbourne', ' CBD', 'VIC']


Example 7: DictWriter with a new calculated column
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import csv

    with open("files/months.csv", "r", newline="") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        row["Quarter"] = (int(row["Numeric"]) - 1) // 3 + 1

    with open("files/months_quarters.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Month", "Quarter"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    with open("files/months_quarters.csv") as f:
        print("".join(f.readlines()[:5]))

**Output:**

.. code-block:: text

    Month,Quarter
    January,1
    February,1
    March,1
    April,2


.. admonition:: Common mistakes
    :class: warning

    - Forgetting ``newline=""``, which can add blank lines between rows on Windows.
    - Doing maths on csv values without ``int()`` or ``float()``: ``"5" + "3"`` is ``"53"``.
    - Treating the header as data. Use ``next(reader)`` or ``DictReader``.
    - Opening the output file with ``"w"`` inside the loop, so only the last row is saved.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    @@import@@ csv

    with open("files/months.csv", "r", newline=@@""@@) as f:
        reader = csv.@@reader@@(f)
        header = @@next@@(reader)
        for row in reader:
            print(row[0])

    with open("files/out.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.@@writerow@@(["Name", "Score"])

.. fillin::

    # months.csv has the header: Month,Abbr,Numeric
    # For the row ['March', 'Mar', '3']:
    print(row[1])              # @@Mar@@
    print(int(row[2]) + 1)     # @@4@@
    print(row[2] + "1")        # @@31@@

    # With DictReader, the same row is a dictionary:
    print(row["Month"])        # @@March@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to total the scores in a csv file.
    :show-code:

    import csv
    total = 0
    with open("files/results.csv", "r", newline="") as f:
        for row in csv.@@DictReader@@(f):
            total += @@int@@(row["Score"])
    with open("files/total.csv", @@"w"@@, newline="") as f:
        writer = csv.@@writer@@(f)
        writer.writerow(["Total", total])

Code ordering
~~~~~~~~~~~~~

**Example 1:** Read a csv file and print each month's abbreviation.

.. ordering::

    import csv
    with open("files/months.csv", "r", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            print(row[1])

----

**Example 2:** Write a list of rows to a new csv file.

.. ordering::

    import csv
    rows = [["Kai", 14], ["Mia", 13]]
    with open("files/students.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Age"])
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

        What does ``csv.reader`` give for each row?

        [x] A list of strings | Correct!
        [ ] A dictionary | Incorrect. That is DictReader.
        [ ] One long string | Incorrect.
        [ ] A tuple of numbers | Incorrect.


    .. multichoice::

        What does ``csv.DictReader`` use as the dictionary keys?

        [x] The values in the header row | Correct!
        [ ] The row numbers | Incorrect.
        [ ] The first column | Incorrect.
        [ ] Letters A, B, C | Incorrect.


    .. multichoice::

        Why use ``next(reader)`` before a loop?

        [x] To read or skip the header row | Correct!
        [ ] To skip the last row | Incorrect.
        [ ] To open the file | Incorrect.
        [ ] To count the rows | Incorrect.


    .. multichoice::

        ``row = ["Ava", "88"]``. What is ``row[1] + "2"``?

        [x] "882" | Correct! csv values are strings, so + joins them.
        [ ] 90 | Incorrect. Use int(row[1]) + 2 for that.
        [ ] "Ava2" | Incorrect.
        [ ] Error | Incorrect.


    .. multichoice::

        Which method writes several rows at once?

        [x] ``writerows()`` | Correct!
        [ ] ``writerow()`` | Incorrect. That writes one row.
        [ ] ``write()`` | Incorrect.
        [ ] ``writeheader()`` | Incorrect. That writes the header.


    .. multichoice::

        Which option reads a tab-separated file?

        [x] ``csv.reader(f, delimiter="\t")`` | Correct!
        [ ] ``csv.reader(f, tab=True)`` | Incorrect.
        [ ] ``csv.tabreader(f)`` | Incorrect.
        [ ] ``csv.reader(f, sep=",")`` | Incorrect.


    .. multichoice::

        Why is ``csv.reader`` better than ``line.split(",")``?

        [x] It correctly handles values that contain commas inside quotes | Correct!
        [ ] It is the only way to read text files | Incorrect.
        [ ] It converts values to numbers | Incorrect. Values are still strings.
        [ ] split() does not work on strings | Incorrect.


    .. multichoice::

        What must be called before writing rows with ``DictWriter`` to get a header row?

        [x] ``writer.writeheader()`` | Correct!
        [ ] ``next(writer)`` | Incorrect.
        [ ] ``writer.header()`` | Incorrect.
        [ ] Nothing, it is automatic | Incorrect.
