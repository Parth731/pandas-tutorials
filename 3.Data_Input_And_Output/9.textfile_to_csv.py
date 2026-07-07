import pandas as pd
import numpy as np

csv_file = "../Data/codingsprints.csv"
txt_file = "../Data/codingsprints.txt"

# Convert a Simple Text File to CSV
df1 = pd.read_csv(txt_file)
df1.to_csv(csv_file, index = None)

# Handling Text Files Without Headers
websites = pd.read_csv(txt_file, header = None)
websites.columns = ['Name', 'Type', 'Website']
websites.to_csv(csv_file, index = None)

# Handling Custom Delimiters
account = pd.read_csv(txt_file, delimiter="/")
account.to_csv(csv_file, index = None)