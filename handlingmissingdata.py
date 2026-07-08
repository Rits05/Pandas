'''
NaN ->not a number
None ->(for object data type )

isnull()
True - NaN is missing
False - value is present
'''
import pandas as pd
data={
    "Name":['ram','rohit','rohan','riya','priya','sohan','raj','simran'],
    "Age":[10,None,30,24,35,45,22,21],
    "Salary":[5000,None,7000,8000,9000,4000,4500,5600],
    "Performance_Score":[85,None,90,76,95,88,80,82]
    }
df=pd.DataFrame(data)
print(df)
'''#True represent the None value
print(df.isnull())
#to print the sum of None value
print(df.isnull().sum())
'''
#droping the None data 
#dropna()
#df.dropna(axis=1,inplace=True)
#axis=0 ->it will work in row
#axis=1 ->it will work in column
'''
df.dropna(inplace=True)
print(df)
'''

#to fill the None value with some default value
#df.fillna(value,inplace=True)
'''df.fillna(0,inplace=True)
print(df)
'''

#how to fill calculated value
'''df["Age"].fillna(df["Age"].mean(),inplace=True)
print(df)

df["Salary"].fillna(df["Salary"].mean(),inplace=True)
print(df)
'''

