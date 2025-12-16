import numpy as np
arr = np.array([1, 3, 7, 1, 2, 6, 0, 1])
arr2=np.array([2,4,5,6])


temp=arr.copy()
arr=arr2.copy()
arr2=temp.copy()
print(arr)
print(arr2)