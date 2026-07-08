#sorting data
#alphabetically
#sorting data in 1 column sort_values()
#df.sort_values(by="Column Name",True/False,inplace=True)
import pandas as pd
data={
    "Name":['Arun','Varun','Karan'],
    "Age":[28,34,22],
    "Salary":[10000,20000,30000]
}
df=pd.DataFrame(data)
print(df)
'''df.sort_values(by="Age",ascending=False,inplace=True)
print("Sorted Age by Descending")
print(df)
df.sort_values(by="Age",ascending=True,inplace=True)
print("Sorted Age by Ascending")
print(df)
'''
#for multiple sorting
'''df.sort_values(by=["Age","Salary"],ascending=[True,False],inplace=True)
print(df)
'''

#summary
'''df["Column Name"].mean()
df["Column Name"].sum()
df["Column Name"].max()
df["Column Name"].min()

'''

'''avg_salary=df["Salary"].mean()
print(avg_salary)
'''
