'''
7. Write a Pandas program to add, subtract, multiple and divide two Pandas Series.
   Sample Series: [2, 4, 6, 8, 10], [1, 3, 5, 7, 9]
'''

import pandas as pd

def function1():
    s1=pd.Series([2, 4, 6, 8, 10])
    s2=pd.Series([1, 3, 5, 7, 9])
    print(f"\1series1\n {s1}\n\nseries2\n{s2}\n")
    print(f"Multiplied series \n{s1*s2}")
    
function1()