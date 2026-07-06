import pandas as pd
import numpy as np

# Creating a Sample DataFrame

df = pd.DataFrame({'Product': ['Carrots', 'Broccoli', 'Banana', 'Banana',
                               'Beans', 'Orange', 'Broccoli', 'Banana'],
                   'Category': ['Vegetable', 'Vegetable', 'Fruit', 'Fruit',
                                'Vegetable', 'Fruit', 'Vegetable', 'Fruit'],
                   'Quantity': [8, 5, 3, 4, 5, 9, 11, 8],
                   'Amount': [270, 239, 617, 384, 626, 610, 62, 90]})
print(df)
print("----------------------------------------------------")

# Create a Pivot Table in Pandas

# Example 1: Get the Total Sales of Each Product
pivot = df.pivot_table(index=['Product'],
                       values=['Amount'],
                       aggfunc='sum')
print(pivot)
print("----------------------------------------------------")

# Example 2: Get the Total Sales of Each Category
pivot = df.pivot_table(index=['Category'],
                       values=['Amount'],
                       aggfunc='sum')
print(pivot)
print("----------------------------------------------------")

# Example 3: Get Total Sales by Category and Product Both
pivot = df.pivot_table(index=['Category', "Product"],
                       values=['Amount'],
                       aggfunc='sum')
print(pivot)
print("----------------------------------------------------")

# Example 4: Get the Mean, Median, Minimum Sale by Category
pivot = df.pivot_table(index=['Category'], values=['Amount'],
                       aggfunc={'median', 'mean', 'min'})
print(pivot)
print("----------------------------------------------------")

# Example 5: Get the Mean, Median, Minimum Sale by Product
pivot = df.pivot_table(index=['Product'], values=['Amount'],
                       aggfunc={'median', 'mean', 'min'})
print(pivot)
print("----------------------------------------------------")
