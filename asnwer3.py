'''
3. Data Cleaning
Fill missing department with 'Unknown'.

Replace missing performance_rating with the average rating.

Drop rows where age is missing.

Remove duplicate rows based on employee_id.
'''
import pandas as pd
df=pd.read_csv(r"C:\Users\Ritika Jha\New folder\pandas\emply_data.csv")
