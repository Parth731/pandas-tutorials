import pandas as pd
import numpy as np

# Creating a Pandas Series Without an Index
data = np.array(['a', 'b', 'c', 'd', 'e'])
s = pd.Series(data)
print(s)
print("----------------------------------------------")

# Creating a Pandas Series With a Custom Index
data = np.array(['a', 'b', 'c', 'd', 'e'])
s = pd.Series(data, index=[1000, 1001, 1002, 1003, 1004])
print(s)
print("----------------------------------------------")

