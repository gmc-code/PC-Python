"""Csv Files: worked examples from the csv_files page.

Run this file and compare the output with the page.
The examples use paths like files/months.csv, so run it from the python_files
folder (the folder that contains the files folder).
"""

# ------------------------------------------------------------
# Example 1: Reading the header and the rows
# ------------------------------------------------------------
print("\n=== Example 1: Reading the header and the rows ===")

import csv

with open("files/months.csv", "r", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    rows = list(reader)

print("Header:", header)
print("Number of rows:", len(rows))
print("First row:", rows[0])
print("Last month:", rows[-1][0])


# ------------------------------------------------------------
# Example 2: Filtering rows
# ------------------------------------------------------------
print("\n=== Example 2: Filtering rows ===")

import csv

with open("files/months.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    short = [row["Month"] for row in reader if len(row["Month"]) <= 5]
print("Short month names:", short)


# ------------------------------------------------------------
# Example 3: Converting strings to numbers
# ------------------------------------------------------------
print("\n=== Example 3: Converting strings to numbers ===")

import csv

with open("files/letter_frequency.csv", "r", newline="") as f:
    reader = csv.DictReader(f)
    freq = {row["letter"]: float(row["frequency"]) for row in reader}

top5 = sorted(freq, key=freq.get, reverse=True)[:5]
print("Most common letters:", top5)
print(f"E makes up {freq['E']:.1%} of English letters")


# ------------------------------------------------------------
# Example 4: Counting values in a column
# ------------------------------------------------------------
print("\n=== Example 4: Counting values in a column ===")

import csv

counts = {}
with open("files/afl_premiers_2000s.csv", "r", newline="") as f:
    for row in csv.DictReader(f):
        team = row["Premiership team"]
        counts[team] = counts.get(team, 0) + 1

for team, n in sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]:
    print(f"{team:<20}{n}")


# ------------------------------------------------------------
# Example 5: Writing a new csv file
# ------------------------------------------------------------
print("\n=== Example 5: Writing a new csv file ===")

import csv

results = [["Ava", 88], ["Ben", 72], ["Cara", 95]]

with open("files/results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Score"])
    writer.writerows(results)

with open("files/results.csv", "r") as f:
    print(f.read())


# ------------------------------------------------------------
# Example 6: Values that contain commas
# ------------------------------------------------------------
print("\n=== Example 6: Values that contain commas ===")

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


# ------------------------------------------------------------
# Example 7: DictWriter with a new calculated column
# ------------------------------------------------------------
print("\n=== Example 7: DictWriter with a new calculated column ===")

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
