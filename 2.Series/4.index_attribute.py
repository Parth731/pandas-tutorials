import pandas as pd
import numpy as np

# Pandas Series Index Attribute

data = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])

# Accessing the index
print("Original Index:", data.index)
print("----------------------------------------------")
# Modifying the index
data.index = ['w', 'x', 'y', 'z']
print("Modified Series:\n", data)
print("----------------------------------------------")

'''
Series.index  # Access index labels

Series.index = new_index  # Modify index labels
'''

# Examples of Pandas Series Index() Attribute

# Example 1. Assigning Duplicate Index Labels
series = pd.Series(['New York', 'Chicago', 'Toronto', 'Lisbon'])
series.index = ['City 1', 'City 1', 'City 3', 'City 3']
print(series)
print("----------------------------------------------")

# Example 2. Retrieving Index Labels
Date = ['1/1/2018', '2/1/2018', '3/1/2018', '4/1/2018']
idx_name = ['Day 1', 'Day 2', 'Day 3', 'Day 4']
sr = pd.Series(data = Date, index=idx_name)
print(sr.index)
print("----------------------------------------------")

# Example 3. Resetting Index to Default
sr.reset_index(drop=True, inplace=True)
print(sr)