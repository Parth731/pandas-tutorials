import pandas as pd
import numpy as np

file = '../Data/students.xlsx'

# Working with Excel files using Pandas

df = pd.read_excel(file)
print(df)
print("------------------------------------------------")

# Loading Multiple Sheets using concat()
'''
sheet_name: Specify the name of the sheet that needs to be used.
index_col: Defines the column to be used as the index.
'''
sheet1 = pd.read_excel(file, 
                        sheet_name = 0, 
                        index_col = 0)

sheet2 = pd.read_excel(file, 
                        sheet_name = 1, 
                        index_col = 0)
newData = pd.concat([sheet1, sheet2])
print(newData)
print("-----------------------------------------------")


# Head() and Tail() methods
'''
head(): Displays the first 5 rows by default.
tail(): Displays the last 5 rows by default.
'''
print(newData.head())
print("-----------------------------------------------")
print(newData.tail())
print("-----------------------------------------------")

# Shape() attribute
print(newData.shape)
print("-----------------------------------------------")

# Sort_values() method
sort_column = newData.sort_values(["English"], ascending=False)
print(sort_column.head(5))
print("------------------------------------------------")
print(newData['Maths'].head())
print("------------------------------------------------")

# Describe() method
print(newData.describe())
print("------------------------------------------------")
print(newData['English'].mean())
print("------------------------------------------------")

newData['Total Marks'] = newData["English"] + newData["Maths"] + newData["Science"]
print(newData['Total Marks'].head())
print("------------------------------------------------")

newData.to_excel('../Data/Output_File.xlsx')

'''
By default, read_excel() loads which sheet from an Excel workbook? - First sheet

Which parameter is used to specify a particular sheet while reading an Excel file? - sheet_name

Which method provides statistical summary of numerical columns? - describe()

What happens when to_excel() is used with an existing file name? -  Overwrites the file
'''