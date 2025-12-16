def hcf(a,b):
    if a>b:
        s=b
    else:
        s=a
    for i in range(1,s+1):
        if ((a%i==0) and (b%i==0)):
            h=i

    return h

a=int(input("enter n1: "))
b=int(input("enter n2 : "))
print(hcf(a,b))
