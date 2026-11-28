"""Json Api: worked examples from the json_API page.

Run this file and compare the output with the page.
The examples use paths like files/months.csv, so run it from the python_files
folder (the folder that contains the files folder).
"""

# ------------------------------------------------------------
# Example 1: Exploring the reply
# ------------------------------------------------------------
print("\n=== Example 1: Exploring the reply ===")

import json

source = '''{"latitude": -37.75, "longitude": 145.0, "timezone": "Australia/Sydney",
  "daily_units": {"time": "iso8601", "temperature_2m_max": "°C", "temperature_2m_min": "°C"},
  "daily": {"time": ["2023-01-17", "2023-01-18", "2023-01-19", "2023-01-20"],
            "temperature_2m_max": [36.7, 24.7, 19.0, 22.3],
            "temperature_2m_min": [19.0, 14.6, 13.5, 13.0]}}'''

data = json.loads(source)
print(type(data))
print(list(data.keys()))
print(list(data["daily"].keys()))
print(data["daily_units"]["temperature_2m_max"])


# ------------------------------------------------------------
# Example 2: Statistics from the lists
# ------------------------------------------------------------
print("\n=== Example 2: Statistics from the lists ===")

import json

source = '''{"daily": {"time": ["2023-01-17", "2023-01-18", "2023-01-19", "2023-01-20"],
            "temperature_2m_max": [36.7, 24.7, 19.0, 22.3],
            "temperature_2m_min": [19.0, 14.6, 13.5, 13.0]}}'''
daily = json.loads(source)["daily"]

maxes = daily["temperature_2m_max"]
hottest = max(maxes)
hottest_day = daily["time"][maxes.index(hottest)]

print("Average max:", round(sum(maxes) / len(maxes), 1))
print("Hottest:", hottest, "on", hottest_day)


# ------------------------------------------------------------
# Example 3: A neat table with zip
# ------------------------------------------------------------
print("\n=== Example 3: A neat table with zip ===")

import json

source = '''{"daily": {"time": ["2023-01-17", "2023-01-18", "2023-01-19", "2023-01-20"],
            "temperature_2m_max": [36.7, 24.7, 19.0, 22.3],
            "temperature_2m_min": [19.0, 14.6, 13.5, 13.0]}}'''
daily = json.loads(source)["daily"]

print(f"{'Date':<12}{'Min':>6}{'Max':>6}{'Range':>7}")
for day, low, high in zip(daily["time"], daily["temperature_2m_min"], daily["temperature_2m_max"]):
    print(f"{day:<12}{low:>6.1f}{high:>6.1f}{high - low:>7.1f}")


# ------------------------------------------------------------
# Example 4: Building the URL from a dictionary
# ------------------------------------------------------------
print("\n=== Example 4: Building the URL from a dictionary ===")

from urllib.parse import urlencode

params = {
    "latitude": -27.47,
    "longitude": 153.03,
    "daily": "temperature_2m_max,temperature_2m_min",
    "timezone": "Australia/Brisbane",
}
url = "https://api.open-meteo.com/v1/forecast?" + urlencode(params)
print(url)


# ------------------------------------------------------------
# Example 6: Saving the reply for testing
# ------------------------------------------------------------
print("\n=== Example 6: Saving the reply for testing ===")

import json

data = {"daily": {"time": ["2023-01-17"], "temperature_2m_max": [36.7]}}

with open("files/weather_saved.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

with open("files/weather_saved.json", encoding="utf-8") as f:
    again = json.load(f)
print(again["daily"]["temperature_2m_max"][0])
