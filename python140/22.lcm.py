def lcm(a,b):
    if a>b:
        gr=a
    else:
        gr=b
    while(True):
        if((gr%a==0) and (gr%b==0)):
            l=gr
            break
        gr+=1
    return l
           

a=int(input("enter n1"))
b=int(input("enter n2"))
print(lcm(a,b))
