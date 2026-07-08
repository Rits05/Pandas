#pd.merge(df1,df2,on="Column_Name",how="type of join")
import pandas as pd
#customer data frame
df_customers=pd.DataFrame({
    "CustomerID":[1,2,3],
    "Name":['Ramesh','Suresh','Mukesh']
})
#order dataframe
df_orders=pd.DataFrame({
    "CustomerID":[1,2,4],
    "OrderAmount":[250,450,350]
})
#merge
df_merge=pd.merge(df_customers,df_orders,on="CustomerID",how="inner")
print('inner join')
print(df_merge)

#outer
df_merge=pd.merge(df_customers,df_orders,on="CustomerID",how="outer")
print('outer join')
print(df_merge)

#left
df_merge=pd.merge(df_customers,df_orders,on="CustomerID",how="left")
print('left join')
print(df_merge)

#right
df_merge=pd.merge(df_customers,df_orders,on="CustomerID",how="right")
print('right join')
print(df_merge)

#cross join
'''
1df=m rows
2df=n rows
m*n rows
'''
