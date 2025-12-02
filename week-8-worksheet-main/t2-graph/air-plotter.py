'''
You have been provided with ‘leeds-central-air-quality.csv’ which is a file containing air quality data for Leeds from the last few years. There are 4 values – particulate matter (25), particulate matter (10), Ozone and Nitrous Oxide which are all different measures of air quality – which are recorded against the date.
Load this file into a suitable data structure.

From this data, create a line plot of the average of the 4 data points against the date.

For example, for the row:
07/09/2024,68,20,25,5

You would plot a point at (68+20+25+5)/4 = 29.5

The X-axis should be the date, the Y-axis should be the average pollution.
'''


import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("leeds-centre-air-quality.csv")
dates = data["date"]
# print(dates)


new_df = data.drop(columns = ['date']).copy()
# print(new_df)

averages = new_df.mean(axis = 1)
# print(averages)

df_averages = averages.dropna()
df_dates = dates.dropna()

df = pd.concat([df_dates,df_averages], axis = 1)
print(df)

plt.plot(df['date'], df[0])
plt.xlabel('dates')
plt.ylabel('average polution')
plt.title('Fraser Hedger Air Quatlity Graph')
plt.savefig('/workspaces/University-Worksheet-1.9-Portfolio-/week-8-worksheet-main/t2-graph/graph.png')
plt.show()