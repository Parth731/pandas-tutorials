import pandas as pd

# Accessing and Modifying the Index

data = {'Name': ['Jake', 'Eve', 'Charlie'],
        'Age': [ 22, 35, 28],
        'Gender': [ 'Male', 'Female', 'Male'],
        'Salary': [40000, 70000, 48000]}
df = pd.DataFrame(data)
print(df.index)
print("------------------------------------------------")

# Setting a Custom Index
# The set_index() method is used to change the index of a DataFrame by setting one or more columns as the new index.

data = {'Name': ['Jake', 'Mike'],
        'Age': [25, 30],
        'Salary': [50000, 55000]}
df = pd.DataFrame(data)
res = df.set_index('Name')
print(res)
print("------------------------------------------------")

# Resetting the Index
# If one need to reset the index back to default integer index, use reset_index() method

data = {'Name': ['Jake', 'Maria', 'Sam'],
        'Age': [25, 30, 22] }
df = pd.DataFrame(data)
res = df.reset_index(drop=True)
print(res)
print("------------------------------------------------")

# Indexing with loc
# The loc[] method in pandas allows to access rows and columns of a dataFrame using their labels, making it easy to retrieve specific data points.
data = {'age': [25, 30], 'city': ['NY', 'LA']}
df = pd.DataFrame(data, index=['Alice', 'Bob'])
row = df.loc['Alice']
print(row)
print("------------------------------------------------")

# Changing the Index
# The set_index() method is used to change the index of a DataFrame by setting one or more columns as the new index.
data = { 'Name': ['Jake', 'Mike', 'Sam'],
         'Age': [25, 30, 22],
         'Salary': [50000, 55000, 40000] }
df = pd.DataFrame(data)
res = df.set_index('Age')
print(res)
print("------------------------------------------------")