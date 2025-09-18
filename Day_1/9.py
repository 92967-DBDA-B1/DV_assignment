'''
9.  i) Create a list of empids and names (10 employees).
   ii) Convert list into Series.
   iii) Convert Series into DataFrame.
   iv) a) Display all records.
      b) Display first five records.
      c) Display last five records.
   v) Save the record in csv file (MyRecord.csv)
'''

import numpy as np
import pandas as pd

def function1():
    empid=list(range(1,11))
    names=['bill','elon','larry','mark','steve','sundar','deep',"pratik","virat","akash"]
    
    emp_series=pd.Series(empid,name="EMP_ID")
    name_series=pd.Series(names,name="Name")
    
    
    
    df=pd.concat([name_series,emp_series],axis=1)
    
    # Displaying all records
    print(f"Displaying all recored \n{df}")
    
    # Displaying first five records
    print(f"\nDisplaying first five recored \n{df.head(5)}")
    
    
    print(f"\nDisplaying last five recored \n{df.tail(5)}")
    
    df.to_csv("Employess.csv")
    print("\nSaved as 'Employee.csv' successfully")
    
    
function1()    