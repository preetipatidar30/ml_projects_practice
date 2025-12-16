import numpy as m
a=m.array([1,2,3,4,5,67,7])
r=m.flip(a)
print(r)
r1=a[::-1]
print(r1)
print(a.dtype)