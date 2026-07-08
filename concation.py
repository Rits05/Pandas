'''
vertically (row-wise)
horizontally (column-wise)
pd.concat([df1,df2],axis=0,ignore_index=True)
'''
#vertically
import pandas as pd
df_Region1=pd.DataFrame({
    'CustomerID':[1,2],
    'Name':['Gopal','Raju']
})

df_Region2=pd.DataFrame({
    'CustomerID':[3,4],
    'Name':['Shyam','Babu']
})
#concatenare vertically
df_concat=pd.concat([df_Region1,df_Region2],axis=0,ignore_index=True)
print(df_concat)

#concatenare horizontally
df_concat=pd.concat([df_Region1,df_Region2],axis=1,ignore_index=True)
print(df_concat)