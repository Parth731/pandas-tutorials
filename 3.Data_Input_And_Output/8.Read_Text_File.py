import pandas as pd
import numpy as np

# Read Text Files with Pandas
'''
Using read_csv()
Using read_table()
Using read_fwf()
'''

# Syntax: data=pandas.read_csv('filename.txt', sep=' ', header=None, names=["Column1", "Column2"])

# In this example, we are using read_csv() function to read the csv file.
df = pd.read_csv("gfg.txt", sep=" ")
print(df)

# In this example, we will make the header filed equal to None. This will create a default header in the output.
df = pd.read_csv("gfg.txt", sep=" ", header=None)
print(df)

# In this example, we will see how to create a header with a name using pandas.
df = pd.read_csv("gfg.txt", sep=" ", header=None, 
                 names=["Team1", "Team2"])
print(df)

# Read Text Files with Pandas Using read_table()

# Example: In this example, we are using read_table() function to read the table.
df = pd.read_table("gfg.txt", delimiter=" ")
print(df)

# Syntax: data=pandas.read_fwf('filename.txt')
# filename.txt: As the name suggests it is the name of the text file from which we want to read data.

# Example: In this example, we are using read_fwf to read the data.
df = pd.read_fwf("gfg.txt")
print(df)
