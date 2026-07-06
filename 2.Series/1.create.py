import pandas as pd
import numpy as np

# Creating a Pandas Series

# Creating an Empty Pandas Series
ser = pd.Series()
print(ser)
print("----------------------------------------------")

# Creating a Series from a NumPy Array
data = np.array(['g', 'e', 'e', 'k', 's'])
ser = pd.Series(data)
print(ser)
print("----------------------------------------------")

# Creating a Series from a List
data_list = ['g', 'e', 'e', 'k', 's']
ser = pd.Series(data_list)
print(ser)
print("----------------------------------------------")

# Creating a Series from a Dictionary
data_dict = {"Geeks": 10, "For": 20, "geeks": 30}
ser = pd.Series(data_dict)
print(ser)
print("----------------------------------------------")

# Creating a Series Using NumPy Functions
# numpy.linspace() for creating evenly spaced numbers over a specified range
# numpy.random.randn() for generating random numbers from a normal distribution.
ser = pd.Series(np.linspace(1, 10, 5))
print(ser)
print("----------------------------------------------")


# Creating a Series Using range()
ser = pd.Series(range(5, 15))
print(ser)
print("----------------------------------------------")

# Creating a Series Using List Comprehension
ser = pd.Series(range(1,20,3), index=[x for x in "abcdefg"])
print(ser)
print("----------------------------------------------")

