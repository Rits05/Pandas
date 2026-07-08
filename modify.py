#adding column
import pandas as pd
data={
    "Name":['ram','rohit','rohan','riya','priya','sohan','raj','simran'],
    "Age":[10,20,30,24,35,45,22,21],
    "Salary":[5000,6000,7000,8000,9000,4000,4500,5600],
    "Performance_Score":[85,78,90,76,95,88,80,82]
    }
df=pd.DataFrame(data)
print(df)
#square brackets df["column_name"]=some_data
#creating a column
'''df["Bouns"]=df["Salary"]*0.1
print(df)
'''

#using insert() to insert data at particular position
#df.insert(loc,"column_name",some_data)
'''df.insert(0,"Employee ID",[10,20,30,40,50,60,70,80])
print(df)
'''

#updating data
#.loc[]
#df.loc[row_index,"column_name"]=new_value
'''df.loc[0,"Salary"]=6600
print(df)
'''

#update whole salary by 5%increment
'''df["Salary"]=df["Salary"]*1.05
print(df)
'''

#removing columns
#df.drop(columns=["Column_name"],inplace=True)
'''df.drop(columns=["Performance_Score"],inplace=True)
print(df)
'''

#removing multiple columns
'''df.drop(columns=["Performance_Score","Age"],inplace=True)
print(df)
'''