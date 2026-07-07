import pandas as pd
import numpy as np
import json
import requests

# Reading JSON Files
# pd.read_json(path_or_buf)

# Create a DataFrame and Convert It to JSON
df = pd.DataFrame([["a", "b"], ["c", "d"]], 
                  columns=["col1", "col2"],
                  index=["row1", "row2"])
print(df.to_json(orient="split"))
print("-----------------------------------------------------")
print(df.to_json(orient="index"))

# Read the JSON File directly from Web Data
'''
requests.get(url) fetches data from the URL.
response.json() converts response to a Python dictionary/list.
json_normalize() converts nested JSON into a flat table.
'''

url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.get(url)
data = pd.json_normalize(response.json())
print("-----------------------------------------------------")
print(data.head())
print("-----------------------------------------------------")

'''
json.load(f): Loads the raw JSON into a Python dictionary.
json_normalize(d['programs']): Extracts the list under the programs key and flattens it into columns.
'''
with open('/content/raw_nyc_phil.json') as f:
    d = json.load(f)
nycphil = pd.json_normalize(d['programs'])
nycphil.head(3)
