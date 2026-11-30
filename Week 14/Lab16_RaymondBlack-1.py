"""
Program name: Plotting Ohio Unemployment Data
Author: Raymond Black
Purpose: The purpose of the program is to visualize information from a CSV file.
Resources: 1) Starter code was obtained from Python Crash Course, 3rd Edition
           "death_valley_highs_lows.py" example.
           2) settings.py from Alien Invasion project for path structure to call the file.
           3) Google search for datetime
           4) Lab15_RaymondBlack-2.py for saving the result to an image file
Date: 2026-11-30
"""

# from resource 1
from pathlib import Path
import matplotlib.pyplot as plt
import csv

# from resource 3
from datetime import datetime

# from resource 2
path = Path.cwd() / "OHUR.csv"
lines = path.read_text(encoding="utf-8").splitlines()

# from resource 1
reader = csv.reader(lines)
header_row = next(reader)

for index, column_header in enumerate(header_row):
    print(index, column_header)

# from resource 1, rewritten for the provided CSV file
dates, values = [], []
for row in reader:
    try:
        current_date = datetime.strptime(row[0], "%Y-%m-%d")
        value = float(row[1])
    except:
        print(f"Missing or invalid data for {row}.")
    else:
        dates.append(current_date)
        values.append(value)

# from resource 4
fig, ax = plt.subplots()
ax.plot(dates, values)

title = "Ohio Unemployment (by Month): \n1976 - 2022"
ax.set_title(title, fontsize=16)
ax.set_xlabel("Date", fontsize=16)
ax.set_ylabel("Unemp Rate", fontsize=16)

plt.tight_layout()
plt.savefig("ohio_unemployment.png", bbox_inches="tight")
