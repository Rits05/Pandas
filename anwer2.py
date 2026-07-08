'''2. Data Selection & Filtering
Select only the name and salary columns.

Get details of employees with a salary greater than 60000.

Find all employees whose city is 'New York' or 'Bangalore'.

Display employees aged between 30 and 40.

Select employees with missing department values.
'''
import pandas as pd
df=pd.read_csv(r"C:\Users\Ritika Jha\New folder\pandas\emply_data.csv")
name_salary=df[['name','salary']]
print("Name and salary column:")
print(name_salary)
high_salary=df[df['salary']>60000]
print("employees with salary greater than 60000")
print(high_salary)
city_filtter_df=df[df['city'].isin(['New York','Bangalore'])]
print("employee in new york or bangalore")
print(city_filtter_df)

age_range_df=df[(df['age']>=30)&(df['age']<=40)]
print("employee aged between 30 and 40")
print(age_range_df[['name','age']])

missing_dept_df=df[df['department'].isnull()]
print("employee with missing department")
print(missing_dept_df[['name','department']])            