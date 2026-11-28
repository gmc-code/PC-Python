"""Xml Files: worked examples from the xml_files page.

Run this file and compare the output with the page.
The examples use paths like files/months.csv, so run it from the python_files
folder (the folder that contains the files folder).
"""

# ------------------------------------------------------------
# Example 1: Looking around the tree
# ------------------------------------------------------------
print("\n=== Example 1: Looking around the tree ===")

import xml.etree.ElementTree as ET

tree = ET.parse("files/employees.xml")
root = tree.getroot()

print("Root tag:", root.tag)
print("Number of children:", len(root))
for child in root:
    print(child.tag, "->", child.find("firstName").text)


# ------------------------------------------------------------
# Example 2: find, findall, findtext and iter
# ------------------------------------------------------------
print("\n=== Example 2: find, findall, findtext and iter ===")

import xml.etree.ElementTree as ET

root = ET.parse("files/employees.xml").getroot()

first_worker = root.find("office_worker")
print(first_worker.find("lastName").text)

print(len(root.findall("office_worker")), "office workers")
print(root.find("writer").findtext("firstName"))

all_first_names = [e.text for e in root.iter("firstName")]
print(all_first_names)


# ------------------------------------------------------------
# Example 3: Indexing from the root
# ------------------------------------------------------------
print("\n=== Example 3: Indexing from the root ===")

import xml.etree.ElementTree as ET

root = ET.parse("files/employees.xml").getroot()
print(root[0][0].text, root[0][1].text)
print(root[1][0].text)
print(root[2].tag, root[2][2].text)


# ------------------------------------------------------------
# Example 4: Reading XML from a string with attributes
# ------------------------------------------------------------
print("\n=== Example 4: Reading XML from a string with attributes ===")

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


# ------------------------------------------------------------
# Example 5: Changing text and attributes, then saving
# ------------------------------------------------------------
print("\n=== Example 5: Changing text and attributes, then saving ===")

import xml.etree.ElementTree as ET

tree = ET.parse("files/employees.xml")
root = tree.getroot()

for worker in root.findall("office_worker"):
    worker.find("gender").text = worker.find("gender").text.upper()
    worker.set("department", "admin")

tree.write("files/employees_changed.xml")
print(ET.tostring(root[0], encoding="unicode"))


# ------------------------------------------------------------
# Example 6: Building a new XML file from a list
# ------------------------------------------------------------
print("\n=== Example 6: Building a new XML file from a list ===")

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


# ------------------------------------------------------------
# Example 7: Removing elements
# ------------------------------------------------------------
print("\n=== Example 7: Removing elements ===")

import xml.etree.ElementTree as ET

root = ET.parse("files/employees.xml").getroot()
for worker in root.findall("office_worker"):
    if worker.findtext("lastName") == "Doe":
        root.remove(worker)
print([child.findtext("firstName") for child in root])
