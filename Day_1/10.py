'''
10. Refer the dataset "Advertising.csv" and perform following tasks.
'''

import pandas as pd
import numpy as np

# i) Read the dataset "Advertising.csv" in data frame.
df=pd.read_csv('./Advertising.csv')


# ii) Print first five records of dataset.
print(f"i) First 5 records \n {df.head(5)}\n")

print('--'*15)

# iii) print last five records from dataset.
print(f"iii) Last 5 records \n {df.tail(5)}\n")

print('--'*15)



# iv) display the column names of the dataset.
print(f"iv)Column names  : {df.columns}\n")

print('--'*15)



# v) display last three records from dataset.
print(f"v)Last 3 records \n {df.tail(3)}\n")

print('--'*15)



# vi) display the information about the dataset.
print(f"vi) Information of dataframe \n ")
df.info()

print('--'*15)




# vii) display data types of each columns.
print(f"vii) Data types of all columns\n{df.dtypes}")

print('--'*15)



# viii) check for null values in the dataset and display the sum of null values inside the column.
print(f"viii) sum of All null values \n{df.isna().sum()}")

print('--'*15)



# ix) drop all null values.
df.dropna(axis=0)


# x) drop a column 'radio' from a dataset and display first ten records.
newdf=df.drop('radio',axis=1)
print(f"x) After dropping column radio {newdf.head(10)}\n")

print('--'*15)



# xi) increase the sales by 10% and add a new column "updated_sales" in dataframe.
df['updated_sales']=df['sales']+(df['sales']*0.1)
print(f"xi) Updated dataframe \n {df.head()} ")


print('--'*15)


# xii) display shape of data.
print(f"xii) Shape of data  \n {df.shape} ")

