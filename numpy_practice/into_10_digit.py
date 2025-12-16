import numpy as np
arr = np.array([1, 3, 7, 1, 2, 6, 0, 1])
arr1=np.char.zfill(arr.astype(str),10)
print(arr1)
