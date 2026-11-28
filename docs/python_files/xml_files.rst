==========================
xml files
==========================

| XML stands for eXtensible Markup Language.
| XML is a markup language.
| XML was designed to store and transport data in a software- and hardware-independent way.


| docs, See: https://docs.python.org/3/library/xml.html
| docs, See: https://docs.python.org/3/library/xml.etree.elementtree.html
| W3schools, See: https://www.w3schools.com/xml/default.asp

| See: https://www.youtube.com/watch?v=73isvEt3wCU
| See: https://www.youtube.com/watch?v=5SlemSWGD1g
| See: https://www.youtube.com/watch?v=j0xr0-IAqyk

.. admonition:: Warning

    | The XML modules are not secure against erroneous or maliciously constructed data. 
    | If you need to parse untrusted or unauthenticated data use the defusedxml Package.
    | defusedxml is a pure Python package that prevents any potentially malicious operation. 

Syntax Summary
--------------

.. code-block:: python

    import xml.etree.ElementTree as ET

    tree = ET.parse("files/employees.xml")   # read a file into a tree
    root = tree.getroot()                    # the outer element, e.g. <employees>

    for worker in root.findall("office_worker"):
        print(worker.find("firstName").text)

    new = ET.SubElement(root, "writer")      # add a child element
    ET.SubElement(new, "firstName").text = "Jane"
    ET.indent(tree)                          # neat indenting
    tree.write("files/new.xml")              # save

.. list-table::
    :widths: 36 64
    :header-rows: 1

    *   - **Syntax**
        - **Meaning**
    *   - ``ET.parse(path)``
        - read an XML file into an ``ElementTree``
    *   - ``ET.fromstring(text)``
        - read XML from a string; gives the root element
    *   - ``tree.getroot()``
        - the root (outermost) element
    *   - ``elem.tag``
        - the tag name, e.g. ``"firstName"``
    *   - ``elem.text``
        - the text between the tags, e.g. ``"John"``
    *   - ``elem.attrib`` / ``elem.get("id")``
        - attributes inside the start tag, e.g. ``<name id="1">``
    *   - ``elem.find("tag")``
        - the **first** child with that tag (or ``None``)
    *   - ``elem.findall("tag")``
        - a **list** of all children with that tag
    *   - ``elem.findtext("tag")``
        - the text of the first matching child
    *   - ``root.iter("tag")``
        - every matching element at **any** depth
    *   - ``root[1][0]``
        - children by index: second child, then its first child
    *   - ``for child in elem:``
        - loop over the direct children
    *   - ``ET.Element("tag")``
        - make a new element
    *   - ``ET.SubElement(parent, "tag")``
        - make a new element and add it to ``parent``
    *   - ``parent.append(elem)``
        - add an existing element as a child
    *   - ``parent.remove(elem)``
        - remove a child element
    *   - ``elem.set("id", "7")``
        - add or change an attribute
    *   - ``ET.indent(tree)``
        - add indenting so the saved file is easy to read
    *   - ``tree.write(path, encoding="utf-8", xml_declaration=True)``
        - save the tree to a file
    *   - ``ET.tostring(root, encoding="unicode")``
        - the XML as a string

.. admonition:: XML vocabulary
    :class: tip

    In ``<writer id="3"><firstName>Anna</firstName></writer>``:
    ``writer`` is a **tag**, ``id="3"`` is an **attribute**, ``Anna`` is **text**,
    and ``firstName`` is a **child** element of ``writer``. Every XML document has exactly one **root** element.

----

xml structure
-----------------------

| XML stores data in a structured way; the author must define both the tags and the document structure.
| XML is a tree of elements.
| In XML, an element is a pair of tags; a start tag and an end tag, usually with text between them. e.g. <name>Joe</name>
| Elements can contain attributes within the start tag as key value pairs. e.g <name id="1">Joe</name>
| Elements can contain text between the tags and other elements. e.g <name id="1">Joe<nickname>Joey</nickname></name>
| The examples used will not include attributes (in order to simplify the coding).

| An example of xml for employees is below.
| ``<employees>`` is the root tag.
| ``<office_worker>`` is a child tag of the root tag.
| ``<firstName>`` is a child tag of the office_worker tag.

.. code-block:: 

    <?xml version="1.0" encoding="UTF-8" ?>
    <employees>
        <office_worker>
            <firstName>John</firstName>
            <lastName>Doe</lastName>
            <gender>Male</gender>
        </office_worker>
        <office_worker>
            <firstName>Peter</firstName>
            <lastName>Jones</lastName>
            <gender>Male</gender>
        </office_worker>
        <writer>
            <firstName>Anna</firstName>
            <lastName>Smith</lastName>
            <gender>Female</gender>
        </writer>
    </employees>

----

Parse xml file
--------------------------------

| Import a part of the xml library using: ``import xml.etree.ElementTree as ET``

| Use ``ET.parse`` to parse an XML source into an element tree.

.. py:function:: ET.parse(source, parser=None)
 
    :param source: a filename or file object containing XML data. 
    :param parser: an optional parser instance. If not given, the standard XMLParser parser is used. 
    
    |  Returns an ElementTree instance.

----

| Use ``getroot()`` to get the root of the element tree object.

.. py:function:: ET.getroot()

    | Returns the root element for the tree, ET.

----

.. py:function:: ET.findall(match, namespaces=None)

    :param match: may be a tag name or a path
    :param namespaces: is an optional mapping from namespace prefix to full name. Pass '' as prefix to move all unprefixed tag names in the expression into the given namespace.

    | Finds all matching subelements, by tag name or path, starting at the root of the tree.
    | Returns a list containing all matching elements in document order.

----

| The code below opens the xml file, ``tree = ET.parse(xml_file_path)`` and parses it into the variable ``tree``.
| ``found_elements = tree.findall("office_worker")`` is used to get a list containing the office_worker data as a list of element objects.
| ``for elem in found_elements:`` iterates over each office_worker list of elements so the text of each element can be obtained.
| e.g.  ``elem.find("firstName").text``


.. code-block::  python

    import xml.etree.ElementTree as ET

    xml_file_path = "files/employees.xml"
    tree = ET.parse(xml_file_path)


    employee_type = "office_worker"
    found_elements = tree.findall(employee_type)
    for elem in found_elements:
        f_name = elem.find("firstName").text
        l_name = elem.find("lastName").text
        gen = elem.find("gender").text
        print(f'{f_name} {l_name} is a {gen.lower()} {employee_type}')

    employee_type = "writer"
    found_elements = tree.findall(employee_type)
    for elem in found_elements:
        f_name = elem.find("firstName").text
        l_name = elem.find("lastName").text
        gen = elem.find("gender").text
        print(f'{f_name} {l_name} is a {gen.lower()} {employee_type}')


| The print output is below:

.. code-block:: 

    John Doe is a male office_worker
    Peter Jones is a male office_worker
    Anna Smith is a female writer

----

.. admonition:: Tasks

    #. Avoid code duplication above by using a list of employee types and iterating over them.
    

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                Avoid code duplication above by using a list of employee types and iterating over them.

                .. code-block:: python

                    import xml.etree.ElementTree as ET

                    xml_file_path = "files/employees.xml"
                    tree = ET.parse(xml_file_path)


                    employee_types = ["office_worker", "writer"]
                    for employee_type in employee_types:
                        found_elements = tree.findall(employee_type)
                        for elem in found_elements:
                            f_name = elem.find("firstName").text
                            l_name = elem.find("lastName").text
                            gen = elem.find("gender").text
                            print(f'{f_name} {l_name} is a {gen.lower()} {employee_type}')



----

Edit tag text
--------------------------------

| Elements can be referred to by numeric indices from the root or from the parent.
| e.g. The text "Peter", the firstName of the second employee (who is at index 1 of the root), is at ``root[1][0].text``.

.. code-block:: 

    <?xml version="1.0" encoding="UTF-8" ?>
    <employees>
        ...
        <office_worker>
            <firstName>Peter</firstName>
            ...
        </office_worker>
    </employees>

| The code below changes "Peter" to "Pete" and saves the change to the file employees2.xml

.. code-block::  python

    import xml.etree.ElementTree as ET

    xml_file_path = "files/employees.xml"
    xml_file_path2 = "files/employees2.xml"
    tree = ET.parse(xml_file_path)
    root = tree.getroot()

    root[1][0].text = "Pete"
    tree.write(xml_file_path2)

----

Fixing indenting
---------------------

.. py:function:: ET.indent(tree, space='  ', level=0)

    :param tree: can be an Element or ElementTree. 
    :param space: space is the whitespace string that will be inserted for each indentation level, two space characters by default
    :param level: For indenting partial subtrees inside of an already indented tree, pass the initial indentation level as level.

    | Appends whitespace to the subtree to indent the tree visually. This can be used to generate pretty-printed XML output.


----

New Elements
---------------------

.. py:function:: ET.Element(tag, attrib={}, **extra)

    :param tag: tag is the element name
    :param attrib: attrib is an optional dictionary, containing element attributes.
    :param extra:  extra contains additional attributes, given as keyword arguments.

    | Appends whitespace to the subtree to indent the tree visually. This can be used to generate pretty-printed XML output.
    | Just use: ``ET.Element(tag)``.

----

Append element
--------------------------------

| Elements can be appended to the root.
| e.g. root.append(emp4_xml)
| ``employer4 = ET.Element("writer")`` creates an element for the new employee.
| ``child = ET.Element("firstName")`` creates an element for the firstName.
| ``child.text = "Jane"`` adds the text value to firstName element. 
| ``employer4.append(child)`` appends the  firstName element to the employer4 element.
| The other child elements are then built and appended to the employer4 element before it is finally appended to the root. 

.. code-block::  python

    import xml.etree.ElementTree as ET

    xml_file_path = "files/employees.xml"
    xml_file_path2 = "files/employees2.xml"
    tree = ET.parse(xml_file_path)
    root = tree.getroot()

    employer4 = ET.Element("writer")

    child = ET.Element("firstName")
    child.text = "Jane"
    employer4.append(child)

    child = ET.Element("lastName")
    child.text = "Austin"
    employer4.append(child)

    child = ET.Element("gender")
    child.text = "Female"
    employer4.append(child)

    root.append(employer4)
    ET.indent(tree, space='    ', level=0)
    tree.write(xml_file_path2)

| The code above appends the xml below:

.. code-block:: 

    <writer>
        <firstName>Jane</firstName>
        <lastName>Austin</lastName>
        <gender>Female</gender>
    </writer>

----

.. admonition:: Tasks

    #. Write a definition to append the employee data from a python dictionary to the xml and use it to add the employee dictionary: {"firstName":"Jane","lastName":"Austin","gender":"Female"}

    .. dropdown::
        :icon: codescan
        :color: primary
        :class-container: sd-dropdown-container

        .. tab-set::

            .. tab-item:: Q1

                Write a definition to append the employee data from a python dictionary to the xml and use it to add the employee dictionary: {"firstName":"Jane","lastName":"Austin","gender":"Female"} using a tag of "writer"

                .. code-block:: python

                    import xml.etree.ElementTree as ET

                    xml_file_path = "files/employees.xml"
                    xml_file_path2 = "files/employees2.xml"
                    tree = ET.parse(xml_file_path)
                    root = tree.getroot()

                    def append_dict_to_xml(tag, d):
                        # create new element
                        elem = ET.Element(tag)
                        for key, val in d.items():
                            # create child element
                            child = ET.Element(key)
                            child.text = val
                            elem.append(child)
                        return elem

                    emp4_dict = {"firstName":"Jane","lastName":"Austin","gender":"Female"}
                    tag = "writer"
                    emp4_xml = append_dict_to_xml(tag, emp4_dict)
                    root.append(emp4_xml)

                    ET.indent(tree, space='    ', level=0)
                    tree.write(xml_file_path2)


    .. code-block:: 

        <employees>
            <office_worker>
                <firstName>John</firstName>
                <lastName>Doe</lastName>
                <gender>Male</gender>
            </office_worker>
            <office_worker>
                <firstName>Peter</firstName>
                <lastName>Jones</lastName>
                <gender>Male</gender>
            </office_worker>
            <writer>
                <firstName>Anna</firstName>
                <lastName>Smith</lastName>
                <gender>Female</gender>
            </writer>
            <writer>
                <firstName>Jane</firstName>
                <lastName>Austin</lastName>
                <gender>Female</gender>
            </writer>
        </employees>

    

----

More Worked Examples
--------------------

| Download all the worked examples on this page as one file: :download:`xml_files_examples.py <files/xml_files_examples.py>`

Example 1: Looking around the tree
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import xml.etree.ElementTree as ET

    tree = ET.parse("files/employees.xml")
    root = tree.getroot()

    print("Root tag:", root.tag)
    print("Number of children:", len(root))
    for child in root:
        print(child.tag, "->", child.find("firstName").text)

**Output:**

.. code-block:: text

    Root tag: employees
    Number of children: 3
    office_worker -> John
    office_worker -> Peter
    writer -> Anna


Example 2: find, findall, findtext and iter
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import xml.etree.ElementTree as ET

    root = ET.parse("files/employees.xml").getroot()

    first_worker = root.find("office_worker")
    print(first_worker.find("lastName").text)

    print(len(root.findall("office_worker")), "office workers")
    print(root.find("writer").findtext("firstName"))

    all_first_names = [e.text for e in root.iter("firstName")]
    print(all_first_names)

**Output:**

.. code-block:: text

    Doe
    2 office workers
    Anna
    ['John', 'Peter', 'Anna']


Example 3: Indexing from the root
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import xml.etree.ElementTree as ET

    root = ET.parse("files/employees.xml").getroot()
    print(root[0][0].text, root[0][1].text)
    print(root[1][0].text)
    print(root[2].tag, root[2][2].text)

**Output:**

.. code-block:: text

    John Doe
    Peter
    writer Female


Example 4: Reading XML from a string with attributes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import xml.etree.ElementTree as ET

    xml_text = """
    <library>
        <book id="1" genre="mystery"><title>Holes</title><pages>272</pages></book>
        <book id="2" genre="drama"><title>Wonder</title><pages>310</pages></book>
    </library>
    """
    library = ET.fromstring(xml_text)
    total = 0
    for book in library.findall("book"):
        title = book.findtext("title")
        pages = int(book.findtext("pages"))
        total += pages
        print(book.get("id"), title, book.attrib["genre"], pages)
    print("Total pages:", total)

**Output:**

.. code-block:: text

    1 Holes mystery 272
    2 Wonder drama 310
    Total pages: 582


Example 5: Changing text and attributes, then saving
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import xml.etree.ElementTree as ET

    tree = ET.parse("files/employees.xml")
    root = tree.getroot()

    for worker in root.findall("office_worker"):
        worker.find("gender").text = worker.find("gender").text.upper()
        worker.set("department", "admin")

    tree.write("files/employees_changed.xml")
    print(ET.tostring(root[0], encoding="unicode"))

**Output:**

.. code-block:: text

    <office_worker department="admin">
    		<firstName>John</firstName>
    		<lastName>Doe</lastName>
    		<gender>MALE</gender>
    	</office_worker>
    	


Example 6: Building a new XML file from a list
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import xml.etree.ElementTree as ET

    students = [("Ava", 13), ("Ben", 14)]

    root = ET.Element("students")
    for name, age in students:
        s = ET.SubElement(root, "student")
        ET.SubElement(s, "name").text = name
        ET.SubElement(s, "age").text = str(age)      # text must be a string

    tree = ET.ElementTree(root)
    ET.indent(tree)
    tree.write("files/students.xml", encoding="utf-8", xml_declaration=True)

    with open("files/students.xml") as f:
        print(f.read())

**Output:**

.. code-block:: text

    <?xml version='1.0' encoding='utf-8'?>
    <students>
      <student>
        <name>Ava</name>
        <age>13</age>
      </student>
      <student>
        <name>Ben</name>
        <age>14</age>
      </student>
    </students>


Example 7: Removing elements
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    import xml.etree.ElementTree as ET

    root = ET.parse("files/employees.xml").getroot()
    for worker in root.findall("office_worker"):
        if worker.findtext("lastName") == "Doe":
            root.remove(worker)
    print([child.findtext("firstName") for child in root])

**Output:**

.. code-block:: text

    ['Peter', 'Anna']


.. admonition:: Common mistakes
    :class: warning

    - ``find()`` returns ``None`` when nothing matches, so ``root.find("boss").text`` gives an ``AttributeError``.
    - ``findall()`` only searches **direct** children. Use ``iter()`` to search at any depth.
    - Element text is always a string: use ``int()`` for numbers, and ``str()`` when setting text.
    - Tags are case-sensitive: ``"firstname"`` does not match ``<firstName>``.
    - Without ``ET.indent()``, new elements are saved on one long line.

----

Extra Practice
--------------

Fill in the code
~~~~~~~~~~~~~~~~

.. fillin::

    import xml.etree.ElementTree as ET

    tree = ET.@@parse@@("files/employees.xml")
    root = tree.@@getroot@@()

    # A list of every office_worker child of the root
    workers = root.@@findall@@("office_worker")

    # The text of the first worker's firstName
    name = workers[0].@@find@@("firstName").@@text@@

    # Save the tree
    tree.@@write@@("files/copy.xml")

.. fillin::

    # Using employees.xml
    print(root.tag)                              # @@employees@@
    print(len(root))                             # @@3@@
    print(root[1].find("firstName").text)        # @@Peter@@
    print(root[2].tag)                           # @@writer@@
    print(root.find("writer").findtext("gender"))  # @@Female@@

Code cloze
~~~~~~~~~~

.. cloze:: python
    :instructions: Drag the items into the gaps to add a new office worker and save the file.
    :show-code:

    import xml.etree.ElementTree as ET
    tree = ET.parse("files/employees.xml")
    root = tree.@@getroot@@()
    worker = ET.@@SubElement@@(root, "office_worker")
    ET.SubElement(worker, "firstName").@@text@@ = "Mia"
    ET.@@indent@@(tree)
    tree.@@write@@("files/employees3.xml")

Code ordering
~~~~~~~~~~~~~

**Example 1:** Print the full name of every office worker.

.. ordering::

    import xml.etree.ElementTree as ET
    tree = ET.parse("files/employees.xml")
    root = tree.getroot()
    for worker in root.findall("office_worker"):
        first = worker.find("firstName").text
        last = worker.find("lastName").text
        print(first, last)

----

**Example 2:** Build a small XML document and print it.

.. ordering::

    import xml.etree.ElementTree as ET
    root = ET.Element("pets")
    pet = ET.SubElement(root, "pet")
    pet.text = "Rex"
    print(ET.tostring(root, encoding="unicode"))

Extra multiple choice questions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. mcqgroup::
    :nav_position: both
    :show-instant-feedback:
    :enable-instant-feedback:
    :shuffle_questions:
    :num_questions: 5


    .. multichoice::

        In ``<age>13</age>``, what is ``elem.text``?

        [x] "13" | Correct! Text is always a string.
        [ ] 13 | Incorrect. Use int(elem.text) to get a number.
        [ ] "age" | Incorrect. That is elem.tag.
        [ ] None | Incorrect.


    .. multichoice::

        What is the difference between ``find()`` and ``findall()``?

        [x] find() gives the first match; findall() gives a list of all matches | Correct!
        [ ] They are the same | Incorrect.
        [ ] findall() searches files, find() searches strings | Incorrect.
        [ ] find() returns a list | Incorrect.


    .. multichoice::

        What does ``root.find("boss")`` return if there is no boss element?

        [x] None | Correct!
        [ ] An empty string | Incorrect.
        [ ] An error | Incorrect. The error comes later if you use .text on None.
        [ ] An empty list | Incorrect. findall() returns an empty list.


    .. multichoice::

        In ``<book id="7">Holes</book>``, how do you get ``"7"``?

        [x] ``book.get("id")`` | Correct!
        [ ] ``book.text`` | Incorrect. That gives "Holes".
        [ ] ``book.tag`` | Incorrect. That gives "book".
        [ ] ``book.find("id")`` | Incorrect. id is an attribute, not a child element.


    .. multichoice::

        Which function adds a new child element to a parent in one step?

        [x] ``ET.SubElement(parent, "tag")`` | Correct!
        [ ] ``ET.Element(parent, "tag")`` | Incorrect. Element() does not attach to a parent.
        [ ] ``parent.add("tag")`` | Incorrect.
        [ ] ``parent.new("tag")`` | Incorrect.


    .. multichoice::

        Which method searches for a tag at **any** depth in the tree?

        [x] ``root.iter("tag")`` | Correct!
        [ ] ``root.findall("tag")`` | Incorrect. It only checks direct children.
        [ ] ``root.find("tag")`` | Incorrect.
        [ ] ``root.get("tag")`` | Incorrect.


    .. multichoice::

        What does ``ET.indent(tree)`` do?

        [x] Adds whitespace so the saved XML is neatly indented | Correct!
        [ ] Checks the indentation of Python code | Incorrect.
        [ ] Removes all whitespace | Incorrect.
        [ ] Sorts the elements | Incorrect.


    .. multichoice::

        ``ET.SubElement(s, "age").text = 14`` causes a problem when saving. Why?

        [x] Element text must be a string; use str(14) | Correct!
        [ ] age is not a valid tag | Incorrect.
        [ ] SubElement cannot set text | Incorrect.
        [ ] 14 is too big | Incorrect.
