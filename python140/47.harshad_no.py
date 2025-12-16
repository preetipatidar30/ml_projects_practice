def harshad(n):
    s=sum(int(i) for i in str(n))
    return n%s==0

n=int(input("enter a no"))
print(harshad(n))