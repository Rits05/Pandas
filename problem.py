'''
1- how many column,rows we don't know
2- which type of text is present 
3- we don't know where data is missing 
'''
#info() is a method which summarise your data
'''
1-number of row and column
2-column name
3-data type
4-non null counts
5-memory usage of the data frame
'''

'''import pandas as pd
df=pd.read_csv("company-sales.csv",encoding="latin1")
print ("dispalying the info of data set")
print(df.info())
'''
#describe
'''import pandas as pd
data={
    "Name":['ram','rohit','rohan','riya','priya','sohan','raj','simran'],
    "Age":[10,20,30,24,35,45,22,21],
    "Salary":[5000,6000,7000,8000,9000,4000,4500,5600],
    "Performance Score":[85,78,90,76,95,88,80,82]
    }
df=pd.DataFrame(data)
print("Sample dataframe")
print(df)
print("Descriptive Statistics")
print(df.describe())
'''

'''
1-how big is your dataset
2- names of the column
'''
#shapes and column

'''import pandas as pd
data={
    "Name":['ram','rohit','rohan','riya','priya','sohan','raj','simran'],
    "Age":[10,20,30,24,35,45,22,21],
    "Salary":[5000,6000,7000,8000,9000,4000,4500,5600],
    "Performance Score":[85,78,90,76,95,88,80,82]
    }
df=pd.DataFrame(data)
print(f"shape:{df.shape}") #shape:(8, 4)
print(f"Column Name:{df.columns}") #Column Name:Index(['Name', 'Age', 'Salary', 'Performance Score'], dtype='object')
'''
