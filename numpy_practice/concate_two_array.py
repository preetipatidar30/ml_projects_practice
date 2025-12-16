import numpy as np
a1=np.array([1,2,3,4,5,6])
a2=np.array([1,2,3,4,5,6])
re=np.concatenate((a1,a2))
print(re)
mu=np.multiply(a1,a2)
print(mu)
mu1=a1*a2
print(mu1)
aa=a1.size
print(aa)