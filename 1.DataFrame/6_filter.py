import pandas as pd
import numpy as np

dataFrame = pd.DataFrame({'Name': [' RACHEL  ', ' MONICA  ', ' PHOEBE  ', '  ROSS    ', 'CHANDLER', ' JOEY    '],
                          'Age': [30, 35, 37, 33, 34, 30],
                          'Salary': [100000, 93000, 88000, 120000, 94000, 95000],                          
                          'JOB': ['DESIGNER', 'CHEF', 'MASUS', 'PALENTOLOGY',
                                  'IT', 'ARTIST']})

# display dataframe
print(dataFrame)
print("----------------------------------------------------")

# Filter Pandas Dataframe with multiple conditions Using loc
'''
Here we will get all rows having Salary greater or equal to 100000 and Age < 40 and their JOB starts with ‘D’ from the dataframe.
'''
print(dataFrame.loc[(dataFrame['Salary']>=100000) & (dataFrame['Age']< 40) & (dataFrame['JOB'].str.startswith('D')), ['Name','JOB']])
print("----------------------------------------------------")

# Filter Pandas Dataframe Using NumPy
'''
Here will get all rows having Salary greater or equal to 100000 and Age < 40 and their JOB starts with ‘D’ from the data frame. We need to use NumPy. 
'''
filtered_values = np.where((dataFrame['Salary']>=100000) & (dataFrame['Age']< 40) & (dataFrame['JOB'].str.startswith('D')))
print(dataFrame.loc[filtered_values])
print("----------------------------------------------------")

# Filter Pandas Dataframe Using Query (eval and query works only with columns)
'''
n this approach, we get all rows having Salary lesser or equal to 100000 and Age < 40, and their JOB starts with ‘C’ from the dataframe. 
'''
print(dataFrame.query('Salary  <= 100000 & Age < 40 & JOB.str.startswith("C").values'))
print("----------------------------------------------------")

# Pandas Boolean indexing multiple conditions standard way ("Boolean indexing" works with values in a column only)
'''
In this approach, we get all rows having Salary greater or equal to 100000 and Age < 40 and their JOB starts with ‘P’ from the dataframe.
'''
print(dataFrame[(dataFrame['Salary']>=100000) & (dataFrame['Age']<40) & dataFrame['JOB'].str.startswith('P')][['Name','Age','Salary']])
print("----------------------------------------------------")

# Eval multiple conditions  ("eval" and "query" works only with columns )
'''
Here, we get all rows having Salary lesser or equal to 100000 and Age < 40 and their JOB starts with ‘A’ from the dataframe. 
'''
print(dataFrame[dataFrame.eval("Salary <=100000 & (Age <40) & JOB.str.startswith('A').values")])