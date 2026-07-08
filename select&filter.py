'''
1-select specific column
2-filter rows
3-combine multiple condition

1-square brackets
2-boolean conditions

selecting column
1- a series
2- dataframe multiple column of data

column=df["column Name"]
subset=df["column1","column2","..."]

filtering rows
boolean indexing

#based on a single condition
filteres_Rows=df[df["Salary"]>50000}

#based on a multiple conditions
filtered_Rows=df[(df["Salary"]>50000)&(df["Column2"]<80000)]
'''

import pandas as pd
data={
    "Name":['ram','rohit','rohan','riya','priya','sohan','raj','simran'],
    "Age":[10,20,30,24,35,45,22,21],
    "Salary":[5000,6000,7000,8000,9000,4000,4500,5600],
    "Performance_Score":[85,78,90,76,95,88,80,82]
    }
df=pd.DataFrame(data)
print("Sample DataFrame")
print(df)
#for single column
'''print("Name (Single Column return series)")
name=df['Name']
print(name)
'''

#for multiple column
'''subset=df[['Name','Salary']] 
print('\nSubset with Name and Salary')
print(subset)
'''

#filter for salary greater than 5000
'''high_salary=df[df['Salary']>5000]
print('Employees with salary>5000')
print(high_salary)
'''

#filter for salary greater than 5000 and age is also greater than 30
'''high_salary=df[(df['Salary']>5000)&(df['Age']>30)]
print('Employees with salary>5000 and age>30')
print(high_salary)
'''

#using OR condition 
'''filtered_or=df[(df['Age']>25) | (df['Performance_Score']>85)]
print("Employs older than 25 OR Performance score > 85")
print(filtered_or)
'''