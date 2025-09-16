'''
6. Write a NumPy program to get the element-wise remainder of an array of numbers from 20 to 50 which are divisible by 3.
'''

import numpy as np 

def function1():
    arr=np.arange(20,51)
    print(f"Original array == {arr}")
    print(F"Mod 3 array == {arr%3}")
    


function1()