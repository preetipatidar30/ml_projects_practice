import numpy as np
arr = np.array([1, 3, 7, 1, 2, 6, 0, 1])
ms=(arr[1:-1]>arr[:2] )& (arr[1:-1]>arr[:-2])
val=np.where(ms)[0] + 1
print(val)
aaaa=np.arange(10,60)
print(aaaa)