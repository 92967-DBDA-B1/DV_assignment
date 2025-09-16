'''
8. Write a Pandas program to convert a NumPy array to a Pandas series.
'''

import numpy as np
import pandas as pd

def function1():
    arr=np.array([1,2,3,4,5])
    df=pd.Series(arr)
    print(df)
    
    
function1()