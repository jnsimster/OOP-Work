import pandas as pd
df = pd.read_csv("data01.csv")

# Code for Problem 1
x = df['median_house_value'].median()
print("Answer to #1 - Median House Value Median:", + x)

# Code for Problem 2
med_room = df['total_rooms'].median()
for y in df.index:
  if df.loc[y, 'total_rooms'] < 500:
    df.loc[y, "total_rooms"] = med_room
print("Answer for #2: See table below")
df

# Code for Problem 3
print("Answer for #3: Housing Median Age < 25")
for z in df.index:
  if df.loc[z, "housing_median_age"] < 25:
     print(df.loc[[z]])

# Code for Problem 4
print("Answer for #4: 2 Graphs")
import matplotlib.pyplot as plt

df.plot(kind = 'box', x = 'total_bedrooms', y = 'population')

df.plot(kind = 'scatter', x = 'median_house_value', y = 'median_income')
plt.show()