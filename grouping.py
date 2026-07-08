#grouping in pandasimport pandas as pd
'''import pandas as pd
data={
    "Name":['Arun','Varun','Karan','Narun','Marun'],
    "Age":[28,34,22,34,28],
    "Salary":[50000,60000,45000,52000,48000]
}
df=pd.DataFrame(data)
print(df)
grouped=df.groupby("Age")["Salary"].sum()
print(grouped)
'''
'''
df.groupby("Age)
age=22>[45000]=45000
age=28 [50000,48000]=98000
age=34 [60000,52000]=112000
'''

#multiple column
import pandas as pd
data={
    "Name":['Arun','Varun','Karan','Narun','Marun'],
    "Age":[28,34,22,34,28],
    "Salary":[50000,60000,45000,52000,48000]
}
df=pd.DataFrame(data)
print(df)
grouped=df.groupby(["Age","Name"])["Salary"].sum()
print(grouped)


'''
1-sum()
2-mean()
3-count()
4-min()
5-max()
6-std()
'''