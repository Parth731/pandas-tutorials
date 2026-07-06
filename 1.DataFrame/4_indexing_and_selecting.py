import pandas as pd
import numpy as np

# Indexing Data using the [] Operator

# 1. Selecting a Single Column
data = pd.read_csv("../Data/nba.csv", index_col="Name")
print("Dataset")
print(data.head(5))
print("-----------------------------------------------")
first = data["Age"]
print("\nSingle Column selected from Dataset")
print(first.head(5))
print("-----------------------------------------------")

# 2. Selecting Multiple Columns
first = data[["Age", "College", "Salary"]]
print("\nMultiple Columns selected from Dataset")
print(first.head(5))
print("-----------------------------------------------")

# Indexing with .loc[ ]
# The .loc[] function is used for label-based indexing. It allows us to access rows and columns by their labels. 

# 1. Selecting a third Row by Label
row = data.loc["John Holland"]
print(row)
print("-----------------------------------------------")

# 2. Selecting Multiple Rows by Label
rows = data.loc[["Avery Bradley", "Jonas Jerebko"]]
print(rows)
print("-----------------------------------------------")

# 3. Selecting Specific Rows and Columns
# Dataframe.loc[["row1", "row2"], ["column1", "column2", "column3"]]
selection = data.loc[["Avery Bradley", "Jonas Jerebko"], ["Team", "Position", "College"]]
print(selection)
print("-----------------------------------------------")

# 4. Selecting All Rows and Specific Columns
# Dataframe.loc[:, ["column1", "column2", "column3"]]
selection = data.loc[:, ["Team", "Position", "College"]]
print(selection)
print("-----------------------------------------------")

# Indexing with .iloc[]

# 1. Selecting a Single Row by Position
row = data.iloc[3]
print(row)
print("-----------------------------------------------")

# 2. Selecting Multiple Rows by Position
rows = data.iloc[[3, 5, 7]]
print(rows)
print("-----------------------------------------------")

# 3. Selecting Specific Rows and Columns by Position
selection = data.iloc[[3, 4], [1, 2]]
print(selection)
print("-----------------------------------------------")

# 4. Selecting All Rows and Specific Columns by Position
selection = data.iloc[:, [1, 2]]
print(selection)
print("-----------------------------------------------")

# Other Useful Indexing Methods

# 1. .head(): Returns the first n rows of a DataFrame
print(data.head(5))
print("-----------------------------------------------")

# 2. .tail(): Returns the last n rows of a DataFrame
print(data.tail(5))
print("-----------------------------------------------")

# 3. .at[]: Access a single value for a row/column label pair
value = data.at["Avery Bradley", "Age"]
print(value)
print("-----------------------------------------------")

# 4. .query(): Query the DataFrame using a boolean expression
result = data.query("Age > 25 and College == 'Duke'")
print(result)
print("-----------------------------------------------")


# ---------------------------------------------------------

# DataFrame.pop()	Return item and drop from DataFrame.
# DataFrame.pop(label)

df = pd.DataFrame({
    'name': ['Alice', 'Bob'],
    'age': [25, 30],
    'city': ['New York', 'Paris']
})
a = df.pop('age')

print(a)
print(df)
print("-----------------------------------------------")

df1 = pd.DataFrame({
    'x': [10, 20],
    'y': [30, 40]
})
df2 = pd.DataFrame()
df2['y'] = df1.pop('y')
print(df1)
print(df2)
print("-----------------------------------------------")

# ------------------------------------------------------

# DataFrame.xs() Return a cross-section (row(s) or column(s)) from the DataFrame.
# Syntax:Series.xs(key, axis=0, level=None, drop_level=True)

sr = pd.Series(['New York', 'Chicago', 'Toronto', 'Lisbon', 'Rio'])
sr.index = ['City 1', 'City 2', 'City 3', 'City 4', 'City 5'] 
print(sr)
print("-----------------------------------------------")

# return cross-section corresponding to
# the 'City 4' label
print(sr.xs(key = 'City 4'))
print("-----------------------------------------------")

df1 = pd.DataFrame({'num_legs': [4, 4, 2, 2],
                  'num_wings': [0, 0, 2, 2],
                  'class': ['Mammal', 'Mammal', 'Mammal', 'Bird'],
                  'animal': ['Cow', 'Elephant', 'Deer', 'Sparrow'],
                  'locomotion': ['Walks', 'Walks', 'Walks', 'Flies']})
df1 = df1.set_index(['class', 'animal', 'locomotion'])
print(df1)
print("-----------------------------------------------")

# return cross-section corresponding to
# the 'Mammal' label
# print(sr.xs(key='Mammal', level=0))
# print("-----------------------------------------------")

# DataFrame.get()	Get item from object for given key (e.g DataFrame column).
# Syntax: DataFrame.get(key, default=None)

nba_data = pd.read_csv("../Data/nba.csv")
print(nba_data.get("Salary"))
print("-----------------------------------------------")
print(nba_data.get(["Salary", "Team", "Name"]))
print("-----------------------------------------------")

# DataFrame.isin()	Return a boolean DataFrame showing whether each element is contained in values.
# Syntax: DataFrame.isin(values)

employees_data = pd.read_csv("../Data/employees.csv")
new = employees_data["Gender"].isin(["Male"])
employees_data[new]
print(employees_data.head())
print("-----------------------------------------------")

# Multiple parameter Filtering Using Pandas DataFrame.isin()
filter1 = employees_data["Gender"].isin(["Female"])
filter2 = employees_data["Team"].isin(["Engineering", "Distribution", "Finance" ])
employees_data[filter1 & filter2]
print(employees_data.head())
print("-----------------------------------------------")


# DataFrame.where()	Return an object of the same shape with entries from self where cond is True otherwise from other.
# DataFrame.where(cond, other=nan, inplace=False, axis=None, level=None, errors='raise', try_cast=False)


df = pd.DataFrame({'A': [1, -2, 3], 'B': [-1, 5, -6]})
res = df.where(df > 0, other=0)
print(res)
print("-----------------------------------------------")

# inplace=True applies the change directly to df without needing to assign it to a new variable.
df = pd.DataFrame({'A': [2, -3, 4], 'B': [-5, 6, -7]})
df.where(df > 0, inplace=True)
print(df)
print("-----------------------------------------------")


df = pd.DataFrame({'Score': [45, 85, 60, 30]})
res = df.where(df['Score'] >= 50, other='Fail')
print(res)
print("-----------------------------------------------")

# DataFrame.mask()	Return an object of the same shape with entries from self where cond is False otherwise from other.
# DataFrame.mask(cond, other=nan, inplace=False, axis=None, level=None, errors='raise', try_cast=False, raise_on_error=None)
df = pd.DataFrame({"A":[12, 4, 5, 44, 1],
                   "B":[5, 2, 54, 3, 2],
                   "C":[20, 16, 7, 3, 8],
                   "D":[14, 3, 17, 2, 6]})
print(df)
print("-----------------------------------------------")
# replace values greater than 10 with -25
print(df.mask(df > 10, -25))
print("-----------------------------------------------")
df = pd.DataFrame({"A":[12, 4, 5, None, 1],
                   "B":[7, 2, 54, 3, None],
                   "C":[20, 16, 11, 3, 8],
                   "D":[14, 3, None, 2, 6]})
# replace the Na values with 1000
print(df.mask(df.isna(), 1000))
print("-----------------------------------------------")

# DataFrame.insert() Insert a column into DataFrame at a specified location.
# DataFrame.insert(loc, column, value, allow_duplicates=False)
df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df.insert(1, 'C', [5, 6])
print(df)
print("-----------------------------------------------")
df = pd.DataFrame({'A': [1, 2]})
df.insert(1, 'B', 100)
print(df)
print("-----------------------------------------------")
df = pd.DataFrame({'B': [10, 20], 'C': [30, 40]})
df.insert(0, 'A', [1, 2])
print(df)
print("-----------------------------------------------")
df = pd.DataFrame({'X': [1, 2]})
df.insert(len(df.columns), 'Y', [9, 8])
print(df)
print("-----------------------------------------------")
df = pd.DataFrame({'A': [10, 20, 30]})
s = pd.Series([100, 200, 300], index=[0, 1, 2])
df.insert(1, 'B', s)
print(df)
print("-----------------------------------------------")
df = pd.DataFrame({'A': [1, 2]})
df.insert(1, 'A', [3, 4])
# raise ValueError(f"cannot insert {column}, already exists")