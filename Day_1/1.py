'''
1. Write a NumPy program to create an array with the values 1, 7, 13, 105 and determine the size of the memory occupied by the array.
'''
import numpy as np

def function1():
    arr=np.array([1,7,13,105])
    print(f"Size occupied by array is {arr.itemsize*arr.size}")
    
    
function1()