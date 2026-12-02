from pathlib import Path

import pandas as pd
#use Path from the pathlib module and create the path as we have done in the past. 
script_folder = Path(__file__).parent      # Folder containing this .py file
csv_path = script_folder / 'data' / 'weather.csv'    # Build the path to the CSV
weather = pd.read_csv(csv_path)#only works if excuting from the terminal
# weather = pd.read_csv('data/weather.csv')#only works if excuting from the terminal
weather.head()


import matplotlib.pyplot as plt

#chart to show temperature over time
weather.plot(kind = 'line', x = 'Date', y = 'Temperature', title = 'Temperature Over Time', marker = 's', legend = False,ylabel = 'Temperature')
plt.show()

# 1	Which days had a temperature below 10°C? Display the matching rows.	Use the same filtering pattern as the grades-below-80 exercise.
cool_days = weather[weather['Temperature'] < 10]
print(cool_days)


# 2	How many days were dry?	Filter first, then use .shape[0].
dry_days = weather[weather['Precipitation'] == 0]
print(dry_days.shape[0])


# 3	Which days were both dry and below 10°C?	Put each condition in parentheses and join them with &.
cool_dry_days = weather[(weather['Precipitation'] == 0) & (weather['Temperature'] < 10)]
print(cool_dry_days)


# 4	Which two days were the windiest? Display both rows, with the windiest day first.	Sort by Wind using ascending=False, then use .head(2).
top_wind_days = weather.sort_values(by='Wind', ascending=False).head(2)
print(top_wind_days)


