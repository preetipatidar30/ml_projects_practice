import math 
def pronic(n):
    arr=[]
    for i in range(0,int(math.sqrt(n))):
        if(i*(i+1)<=n):
            arr.append(i*(i+1))
    return  arr
n=int(input("enter a no"))
print(pronic(n))