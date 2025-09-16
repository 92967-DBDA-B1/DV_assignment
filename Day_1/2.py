'''
2. Write a NumPy program to create an element-wise comparison (greater, greater_equal, less and less_equal) of two given arrays.
'''
import numpy as np 

def function1():
   arr=np.array([10,11,12,13]) 
   arr2=np.array([8,9,10,11])
   
   print(f"Is array 1 greater than array 2 element wise {arr>arr2}")
   print(f"Is array 1 greater than equal to array 2 element wise {arr>=arr2}")   
   print(f"Is array 1 less than array 2 element wise {arr<arr2}")   
   print(f"Is array 1 less than equal to array 2 element wise {arr<=arr2}")   

   
   
function1()