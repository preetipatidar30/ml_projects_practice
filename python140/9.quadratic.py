import math
a=int(input("Enter a: "))
b=int(input("Enter b: "))
c=int(input("Enter c: "))
d= b*b - 4*a*c
if d>0:
    root1=(-b + math.sqrt(d))/(2*a)
    root2=(-b - math.sqrt(d))/(2*a)
    print("Real and different roots are:",root1,root2)

elif d==0:
    root1=root2=-b/(2*a)
    print("Real and same roots are:",root1,root2)
else:
    r= -b/(2*a)
    i= math.sqrt(-d)/(2*a)
    print("root1={r}+{i}i")
    print("root2={r}-{i}i")