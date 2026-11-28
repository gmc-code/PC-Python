"""Copy two columns of afl_premiers_2000s.csv into a tab-separated file using csv.DictWriter.

The data files are found in the same folder as this script, so it works
wherever it is run from.
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent   # the folder this script is in

csv_path = HERE / "afl_premiers_2000s.csv"
csv_path2 = HERE / "afl_premiers_2000s_tabbed.csv"

with open(csv_path, 'r', newline='') as csv_file:
    csv_reader = csv.DictReader(csv_file)

    with open(csv_path2, 'w', newline='') as new_file:
        fieldnames = ["Year", "Premiership team"]
        csv_writer = csv.DictWriter(new_file,
                                    fieldnames=fieldnames,
                                    delimiter='\t')
        csv_writer.writeheader()
        for line in csv_reader:
            fieldnames_dict = {key: line[key] for key in fieldnames}
            csv_writer.writerow(fieldnames_dict)
