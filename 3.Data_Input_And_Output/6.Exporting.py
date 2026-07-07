import pandas as pd
import numpy as np

# Exporting Pandas DataFrame to JSON File

df = pd.DataFrame([['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']],
                  index=['row 1', 'row 2', 'row 3'],
                  columns=['col 1', 'col 2', 'col 3'])

df.to_json('../Data/file.json', orient='split', compression='infer', index=True)
df = pd.read_json('../Data/file.json', orient='split', compression='infer')
print(df)
print("-----------------------------------------------------")

# Example 2: Exporting a More Detailed DataFrame
df = pd.DataFrame(data=[
    ['15135', 'Alex', '25/4/2014'],
    ['23515', 'Bob', '26/8/2018'],
    ['31313', 'Martha', '18/1/2019'],
    ['55665', 'Alen', '5/5/2020'],
    ['63513', 'Maria', '9/12/2020']],
    columns=['ID', 'NAME', 'DATE OF JOINING'])

df.to_json('../Data/file.json', orient='split', compression='infer')

df = pd.read_json('../Data/file.json', orient='split', compression='infer')
print(df)
print("-----------------------------------------------------")

# JSON Orientations in Pandas
print(df.to_json('../Data/file.json', orient='records')) 
# df.to_json('file.json', orient='records') converts the DataFrame into a list of dictionaries format

'''
What is the primary purpose of using the to_json() method in Pandas? - 
To export a DataFrame into JSON format for storage or sharing

What will happen if you remove index=True from the following code?
df.to_json('file.json', orient='split', index=True)
Row index labels will not be included in the JSON output

Consider the following code:
import pandas as pd
df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df.to_json('file.json', orient='records')
What will be the structure of the JSON file?
A list of dictionaries where each dictionary represents a row
'''