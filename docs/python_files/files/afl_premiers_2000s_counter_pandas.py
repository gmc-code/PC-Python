"""Count premiership and runner-up appearances since 2000 using pandas (pip install pandas).

The data files are found in the same folder as this script, so it works
wherever it is run from.
"""
import pandas as pd
from pathlib import Path

HERE = Path(__file__).parent   # the folder this script is in

def process_data(csv_path):
    # Read the csv file into a pandas DataFrame
    df = pd.read_csv(csv_path)

    # Concatenate the 'Premiership team' and 'Runner-up' columns
    teams = pd.concat([df['Premiership team'], df['Runner-up']])

    # Use value_counts to get the number of times each team is listed
    team_counts = teams.value_counts()

    return team_counts

csv_path = HERE / "afl_premiers_2000s.csv"
print(process_data(csv_path))
