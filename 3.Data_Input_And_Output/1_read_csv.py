import pandas as pd
import numpy as np

df = pd.read_csv("../Data/people_data.csv")
print(df)
print("----------------------------------------------")

# read_csv() function
# pd.read_csv(filepath_or_buffer, sep=' ,' , header='infer',  index_col=None, usecols=None, engine=None, skiprows=None, nrows=None)

# 1. Read specific columns using read_csv
df = pd.read_csv("../Data/people_data.csv", usecols=["First Name", "Email"])
print(df)
print("----------------------------------------------")

# 2. Setting an Index Column (index_col)
df = pd.read_csv("../Data/people_data.csv", index_col="First Name")
print(df)
print("----------------------------------------------")

# 3. Handling Missing Values Using read_csv
df = pd.read_csv("../Data/people_data.csv", na_values=["N/A", "Unknown"])
print(df)
print("-----------------------------------------------")

# 4. Reading CSV Files with Different Delimiters
data = """totalbill_tip, sex:smoker, day_time, size
16.99, 1.01:Female|No, Sun, Dinner, 2
10.34, 1.66, Male, No|Sun:Dinner, 3
21.01:3.5_Male, No:Sun, Dinner, 3
23.68, 3.31, Male|No, Sun_Dinner, 2
24.59:3.61, Female_No, Sun, Dinner, 4
25.29, 4.71|Male, No:Sun, Dinner, 4"""

with open("sample.csv", "w") as file:
    file.write(data)
print(data)
print("-----------------------------------------------")
df = pd.read_csv('sample.csv',
                 sep='[:, |_]',  
                 engine='python')
print(df)
print("-----------------------------------------------")

# 5. Using nrows in read_csv()
df = pd.read_csv("../Data/people_data.csv", nrows=3)
print(df)
print("-----------------------------------------------")

# 6. Using skiprows in read_csv()
df= pd.read_csv("../Data/people_data.csv")
print("Previous Dataset: ")
print(df)
print("-----------------------------------------------")
df = pd.read_csv("../Data/people_data.csv", skiprows = [4,5])
print("Dataset After skipping rows: ")
print(df)
print("-----------------------------------------------")

# 7. Parsing Dates (parse_dates)
df = pd.read_csv("../Data/people_data.csv", parse_dates=["Date of birth"])
print(df.info())
print("-----------------------------------------------")

# Loading a CSV Data from a URL
url = "https://media.geeksforgeeks.org/wp-content/uploads/20241121154629307916/people_data.csv"
df = pd.read_csv(url)
print(df)
print("-----------------------------------------------")

'''
Which method is used to read a CSV file in pandas? - pd.read_csv()

Which parameter is used to select specific columns while reading a CSV file? - usecols

What is the purpose of the index_col parameter? - To set a column as the DataFrame index

Which parameter is used to limit the number of rows read from a CSV file? - nrows

'''
