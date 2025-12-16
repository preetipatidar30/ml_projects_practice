import numpy as np
arr=np.array([[1,2,3,4],[12,1,3,43]])
arr1=np.pad(arr,pad_width=1,mode="constant",constant_values=0)
print(arr1)
