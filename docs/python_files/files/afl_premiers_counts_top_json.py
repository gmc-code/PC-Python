"""Keep only the clubs with 13 or more premierships and save them to a new JSON file.

The data files are found in the same folder as this script, so it works
wherever it is run from.
"""
# see: https://en.wikipedia.org/wiki/VFL/AFL_premiership_and_grand_final_statistics for data for csv

import json
from pathlib import Path

HERE = Path(__file__).parent   # the folder this script is in

json_path = HERE / "afl_premiers_counts.json"
json_path2 = HERE / "afl_premiers_top.json"

data_list = []
keys_to_keep = ["Club", "Premierships Total"]
mainkey = "premiers"
with open(json_path, encoding='utf-8') as f:
    json_data = json.load(f)
    # append data
    for entry in json_data[mainkey]:
        if int(entry["Premierships Total"]) >= 13:
            entry_dict = {key: entry[key] for key in keys_to_keep}
            data_list.append(entry_dict)

data = {mainkey: data_list}
# Open a json writer, and use the json.dumps() function to dump data
with open(json_path2, 'w', encoding='utf-8') as f2:
    json.dump(data, f2, indent=4)
