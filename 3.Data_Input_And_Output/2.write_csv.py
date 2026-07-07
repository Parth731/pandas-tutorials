import pandas as pd
import numpy as np

# Saving a Pandas Dataframe as a CSV
import pandas as pd
nme = ["Aparna", "Pankaj", "Sudhir", "Geeku"]
deg = ["MBA", "BCA", "M.Tech", "MBA"]
scr = [90, 40, 80, 98]
data = {'Name': nme, 'Degree': deg, 'Score': scr}
df = pd.DataFrame(data)
print(df)
print("-----------------------------------------------------")

# Export CSV to a Working Directory
df.to_csv('../Data/file1.csv')

# Saving CSV Without Headers and Index
df.to_csv("../Data/file2.csv", header=False, index=False)
df = pd.read_csv("../Data/file2.csv", header=None)
print(df)
print("-----------------------------------------------------")

users = {
    "Name": ["Amit", "Cody", "Drew"],
    "Age": [20, 21, 25]
}
df = pd.DataFrame(users)
df.to_csv("../Data/Users.csv", sep="\t", index=False)
new_df = pd.read_csv("../Data/Users.csv", sep="\t")
print(new_df)