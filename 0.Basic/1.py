# Data Structures in Pandas

# 1. Pandas Series

import pandas as pd
import numpy as np

data = np.array(['g', 'e', 'e', 'k', 's'])
s = pd.Series(data)
print("Pandas Series:")
print(s)

# 2. Pandas DataFrame

df = pd.DataFrame()
print(df)
print("----------------------------------------------------")
lst = ['Geeks', 'For', 'Geeks', 'is', 'portal', 'for', 'Geeks']
df = pd.DataFrame(lst) 
print(df)
print("-------------------------------------------")

# Operations in Pandas

# 1. Loading Data:

df = pd.read_csv("../Data/pandas_data.csv")
print(df.head())
print("-------------------------------------------")

# 2. Viewing and Exploring Data

print(df.info())
print("-------------------------------------------")

# 3. Handling Missing Data
print(df.isnull().sum())
df = df.fillna(0)
print("----------------------------------------------")

# 4. Selecting and Filtering Data:
ages = df[df['age'] > 25]
print(ages)
print("----------------------------------------------")

# 5. Adding and Removing Columns
df['total'] = df['a'] + df['b']
print(df.head())
print("----------------------------------------------")

# 6. Grouping Data (GroupBy)
res = df.groupby('category')['sales'].sum()
print(res)
print("----------------------------------------------")