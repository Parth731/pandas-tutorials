import pandas as pd
import numpy as np
import json

# 1. Using pd.read_json() to Read JSON Files in Pandas
df = pd.read_json('../Data/data.json')
print(df.head())
print("-----------------------------------------------------")

# 2. Using json Module and pd.json_normalize() method
data = {"One": {"0": 60, "1": 60, "2": 60, "3": 45, "4": 45, "5": 60},
        "Two": {"0": 110, "1": 117, "2": 103, "3": 109, "4": 117, "5": 102}}
json_data = json.dumps(data)
df_normalize = pd.json_normalize(json.loads(json_data))
print("\nDataFrame using JSON module and `pd.json_normalize()` method:")
print(df_normalize)
print("-----------------------------------------------------")

# 3. Using pd.DataFrame with a Dictionary
'''
If JSON data is stored as a dictionary we can directly use pd.DataFrame() convert it into a structured DataFrame.
'''
df = pd.DataFrame(data)
print(df)
print("-----------------------------------------------------")