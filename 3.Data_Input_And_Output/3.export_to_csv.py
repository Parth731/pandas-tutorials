import pandas as pd
import numpy as np

# Creating a Sample DataFrame
scores = {'Name': ['a', 'b', 'c', 'd'],
          'Score': [90, 80, 95, 20]}
df = pd.DataFrame(scores)
print(df)
print("-----------------------------------------------------")

# Exporting DataFrame to CSV
df.to_csv("../Data/output.csv")

# 1. Remove Index Column
df.to_csv("../Data/output.csv", index=False)

# 2. Export only selected columns
df.to_csv("../Data/output.csv", columns = ['Name'])

# 3. Exclude Header Row 
df.to_csv("../Data/output.csv", header=False)

# 4. Handling Missing Values
df.to_csv("../Data/output.csv", na_rep = 'nothing')
# Output: The CSV file is saved successfully with the specified changes.

# 5. Change Column Separator 
df.to_csv("../Data/output.csv", sep = '\t')

'''
Which Pandas function is used to export a DataFrame to a CSV file? - to_csv()

Which parameter allows exporting only selected columns? - columns

Which parameter is used to replace missing (NaN) values in the CSV file? - na_rep

How can you change the default comma separator in a CSV file to a tab? - sep='\t'
'''