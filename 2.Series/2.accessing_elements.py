import pandas as pd
import numpy as np

# Accessing elements of a Pandas Series

# Accessing Element from Series with Position

# Accessing the First Element of Series
data = np.array(['g', 'e', 'e', 'k', 's', 'f',
                 'o', 'r', 'g', 'e', 'e', 'k', 's'])
ser = pd.Series(data)
print(ser[0])
print("----------------------------------------------")

# Accessing First 5 Elements of Series
print(ser[:5])
print("----------------------------------------------")

# Accessing Last 10 Elements of Series
print(ser[-10:])
print("----------------------------------------------")

# Accessing First 5 Elements of Series in nba.csv File
df = pd.read_csv("../Data/nba.csv")
ser = pd.Series(df['Name'])
print(ser.head(10))
print("----------------------------------------------")

# Now we access first 5 elements of series.
print(ser[:5])
print("----------------------------------------------")


# Accessing Element Using Label (index)

# Accessing a Single Element Using index Label
data = np.array(['g', 'e', 'e', 'k', 's', 'f',
                 'o', 'r', 'g', 'e', 'e', 'k', 's'])
ser = pd.Series(data, index=[10, 11, 12, 13, 14,
                             15, 16, 17, 18, 19, 20, 21, 22])
print(ser[16])
print("----------------------------------------------")

# Accessing a Multiple Element Using index Label
print(ser[[10, 11, 12, 13, 14]])
print("----------------------------------------------")

# Access Multiple Elements by Providing Label of Index
ser = pd.Series(np.arange(3, 9), index=['a', 'b', 'c', 'd', 'e', 'f'])
print(ser[['a', 'd']])
print("----------------------------------------------")

# Accessing a Multiple Element Using Index Label in nba.csv File
df = pd.read_csv("../Data/nba.csv")
ser = pd.Series(df['Name'])
print(ser.head(10))
print("----------------------------------------------")
print(ser[[0, 3, 6, 9]])