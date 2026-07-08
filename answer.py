'''
1. Data Loading & Inspection
Load the dataset into a pandas DataFrame.

Display the first 5 and last 5 rows.

Check the shape of the dataset (rows & columns).

Get the column names and data types.

Generate descriptive statistics for numerical columns.

Show the count of non-null values in each column.
'''
'''import pandas as pd
df=pd.read_csv(r"C:\Users\Ritika Jha\New folder\pandas\emply_data.csv")
print("first 5 rows:")
print(df.head(5))
print("last 5 rows:")
print(df.tail(5))
print(f"shape of the dataset:{df.shape}")
print(f"Rows:{df.shape[0]}, Columns:{df.shape[1]}")
print("column names and data types:")
print(df.dtypes)
print("describe statistics")
print(df.describe())
print('non null values count')
print(df.count())
'''

'''
2. Data Selection & Filtering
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