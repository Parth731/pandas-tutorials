import pandas as pd
import numpy as np

# Binary operations on Pandas DataFrame and Series

# Binary Operations on Pandas Series

# 1. Arithmetic Operations on Series
s1 = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
s2 = pd.Series([1, 2, 3], index=['a', 'b', 'c'])

# Adding the two Series
result = s1 + s2
print(result)
print("----------------------------------------------")

# 2. Comparison Operations on Series
s1 = pd.Series([10, 20, 30])
s2 = pd.Series([10, 25, 30])

# Comparing the two Series
result = s1 == s2
print(result)
print("----------------------------------------------")

# Binary Operations on Pandas DataFrame

# 1. Arithmetic Operations on DataFrames
df1 = pd.DataFrame({'A': [10, 20, 30], 'B': [40, 50, 60]})
df2 = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})

# Subtracting the DataFrames
result = df1 - df2
print(result)
print("----------------------------------------------")

# 2. Comparison Operations on DataFrames
df1 = pd.DataFrame({'A': [10, 20, 30], 'B': [40, 50, 60]})
df2 = pd.DataFrame({'A': [5, 15, 35], 'B': [30, 60, 55]})

# Checking if elements of df1 are greater than df2
result = df1 > df2
print(result)
print("----------------------------------------------")

# Logical Operations on DataFrame and Series

# Example: Logical AND on Series
s1 = pd.Series([True, False, True])
s2 = pd.Series([False, False, True])

# Applying logical AND
result = s1 & s2
print(result)
print("----------------------------------------------")

# Handling Missing Data in Binary Operations
df1 = pd.DataFrame({'A': [1, 2, None], 'B': [4, None, 6]})
df2 = pd.DataFrame({'A': [1, None, 3], 'B': [None, 5, 6]})

# Adding the DataFrames
result = df1 + df2
print(result)