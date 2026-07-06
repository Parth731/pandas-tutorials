import pandas as pd
import numpy as np

# 1. Sorting a DataFrame by a Single Column
data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'Score': [85, 90, 95, 80]}
df = pd.DataFrame(data)
sorted_df = df.sort_values(by='Age')
print(sorted_df)
print("----------------------------------------------------")
sorted_df = df.sort_values(by='Age',ascending=False)
print(sorted_df)
print("----------------------------------------------------")

# 2. Sorting a DataFrame by Multiple Columns
sorted_df = df.sort_values(by=["Age","Score"])
print(sorted_df)
print("----------------------------------------------------")
# This will sort first by Age and if multiple rows have the same Age, it will then sort those rows by Salary.

# 3. Sorting DataFrame with Missing Values
data_with_nan = {"Name": ["Alice", "Bob", "Charlie", "David"],"Age": [28, 22, None, 22]}
df_nan = pd.DataFrame(data_with_nan)

sorted_df = df_nan.sort_values(by="Age", na_position="first")
print(sorted_df)
print("----------------------------------------------------")

# 4. Sorting by Index
data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'Score': [85, 90, 95, 80]}
df = pd.DataFrame(data)

df_sorted_by_index = df.sort_index()
print(df_sorted_by_index)
print("----------------------------------------------------")

# We can also sort by index in descending order by passing the ascending=False argument
df_sorted_by_index = df.sort_index(ascending=False)
print(df_sorted_by_index)
print("----------------------------------------------------")

# 5. Choosing a Sorting Algorithm

# 1. QuickSort (kind='quicksort'): It is a highly efficient, divide-and-conquer sorting algorithm. It selects a "pivot" element and partitions the dataset into two halves: one with elements smaller than the pivot and the other with elements greater than the pivot.
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [28, 22, 25, 22, 28],
    "Score": [85, 90, 95, 80, 88]
}
df = pd.DataFrame(data)
sorted_df = df.sort_values(by="Age", kind="quicksort")
print(sorted_df)
print("----------------------------------------------------")

# 2. MergeSort (kind='mergesort'): Divides the dataset into smaller subarrays, sorts them and then merges them back together in sorted order.
sorted_df = df.sort_values(by="Age", kind="mergesort")
print(sorted_df)
print("----------------------------------------------------")

# 3. HeapSort (kind= 'heapsort'): It is another comparison-based sorting algorithm that builds a heap data structure to systematically extract the largest or smallest element and reorder the dataset.
sorted_df = df.sort_values(by="Age", kind="heapsort")
print(sorted_df)
print("----------------------------------------------------")

# 6. Applying Custom Sorting Logic
sorted_df = df.sort_values(by='Name', key=lambda col: col.str.lower())
print(sorted_df)
print("----------------------------------------------------")
