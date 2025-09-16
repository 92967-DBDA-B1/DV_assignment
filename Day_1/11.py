'''
11. Refer the dataset "Salaries.csv" and perform following tasks.
'''

import pandas as pd

df=pd.read_csv("Salaries .csv")

print(f"ii ) Display first 5 records\n {df.head(5)}")
print('--'*35)
print(f"iii ) Display first 10 records\n {df.head(10)}")
print('--'*35)
print(f"iv ) Display last 5 records\n {df.tail(5)}")
print('--'*35)
print(f"v ) Display last 10 records\n {df.tail(10)}")
print('--'*35)
print(f"vi ) Displaying column names \n {df.columns}")
print('--'*35)
print(f"vii ) Displaying shape names \n {df.shape}")
print('--'*35)
print(f"viii) Describing the data \n {df.describe()}")
print('--'*35)
df.info()
print('--'*35)
print(f"x) Datatypes of each column \n {df.dtypes}")
print('--'*35)
print(f"xi) maximum,minimum,std \n {df.describe()}")
print('--'*35)
print(f"xii)All null values \n {df.isna().sum()}")
print('--'*35)
print("No mmissing values...")














