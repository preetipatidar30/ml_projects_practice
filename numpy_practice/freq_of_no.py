import numpy as np
a= np.array([1,2,3,4,5,5])
v,c=np.unique(a,return_counts=True)
print(c)
print(v)
n=int(input("enter n"))
freq= np.sum(a==n)
print(freq)