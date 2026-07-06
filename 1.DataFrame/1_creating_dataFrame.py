import pandas as pd
import numpy as np

# Creating an Empty DataFrame
df = pd.DataFrame()
print(df)
print("----------------------------------------------------")

# Creating a DataFrame from a List
lst = ['Geeks', 'For', 'Geeks', 'is', 'portal', 'for', 'Geeks']
df = pd.DataFrame(lst)
print(df)
print("----------------------------------------------------")

# Creating DataFrame from dict of Numpy Array
data = { 'A': np.array([1, 4, 7]),
         'B': np.array([2, 5, 8]),
         'C': np.array([3, 6, 9]) }
df = pd.DataFrame(data)
print(df)
print("----------------------------------------------------")

# Creating a DataFrame from a List of Dictionaries  
data = [
    {'name': 'Mike', 'degree': 'MBA', 'score': 90},
    {'name': 'Dan', 'degree': 'BCA', 'score': 40},
    {'name': 'Emilia', 'degree': 'M.Tech', 'score': 80},
]
df = pd.DataFrame(data)
print(df)
print("----------------------------------------------------")

# Creating a DataFrame from Lists or Arrays
data = [['tom', 10], ['nick', 15], ['juli', 14]]
df = pd.DataFrame(data, columns=["Name", "Age"])
print(df)
print("----------------------------------------------------")

# Another example is to create a Pandas DataFrame by passing lists of dictionaries and row indexes.
data = [{'b': 2, 'c': 3}, {'a': 10, 'b': 20, 'c': 30}]
df = pd.DataFrame(data, index=["first", "second"])
print(df)
print("----------------------------------------------------")

# Creating a DataFrame from Another DataFrame
original_df = pd.DataFrame({
    'Name':["Tom", "Nick", "Krish", "Jack"],
    "Age": [20, 21, 19, 20]
})
new_df = original_df[["Name"]]
print(new_df)
print("----------------------------------------------------")

# Create DataFrame from a Dictionary of Series
d = {'one': pd.Series([10, 20, 30, 40],
                      index=['a', 'b', 'c', 'd']),
     'two': pd.Series([10, 20, 30, 40],
                      index=['a', 'b', 'c', 'd'])}
df = pd.DataFrame(d)
print(df)
print("----------------------------------------------------")

# Create DataFrame using the zip() function
Name = ['tom', 'krish', 'nick', 'juli']
Age = [25, 30, 26, 22]
list_of_tuples = list(zip(Name, Age))
print(list_of_tuples)
df = pd.DataFrame(list_of_tuples, columns=["Name", "Age"])
print(df)
print("----------------------------------------------------")

# Create a DataFrame by Proving the Index Label
data = {'Name': ['Tom', 'Jack', 'nick', 'juli'],
        'marks': [99, 98, 95, 90]}

df = pd.DataFrame(data, index=["rank1", "rank2", "rank3", "rank4"])
print(df)