"""File Conversions: worked examples from the file_conversions page.

Run this file and compare the output with the page.
The examples use paths like files/months.csv, so run it from the python_files
folder (the folder that contains the files folder).
"""

# ------------------------------------------------------------
# Example 1: csv to json, with numbers converted
# ------------------------------------------------------------
print("\n=== Example 1: csv to json, with numbers converted ===")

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


# ------------------------------------------------------------
# Example 2: json to csv with chosen columns
# ------------------------------------------------------------
print("\n=== Example 2: json to csv with chosen columns ===")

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


# ------------------------------------------------------------
# Example 3: xml to json using ElementTree
# ------------------------------------------------------------
print("\n=== Example 3: xml to json using ElementTree ===")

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


# ------------------------------------------------------------
# Example 4: json to xml using ElementTree
# ------------------------------------------------------------
print("\n=== Example 4: json to xml using ElementTree ===")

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


# ------------------------------------------------------------
# Example 5: csv to xml
# ------------------------------------------------------------
print("\n=== Example 5: csv to xml ===")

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


# ------------------------------------------------------------
# Example 6: Checking a round trip
# ------------------------------------------------------------
print("\n=== Example 6: Checking a round trip ===")

import csv
import json

with open("files/months.csv", newline="") as f:
    original = list(csv.DictReader(f))

text = json.dumps({"months": original})
back = json.loads(text)["months"]

print("Same data after the round trip:", original == back)
print(len(back), "rows,", list(back[0].keys()))
