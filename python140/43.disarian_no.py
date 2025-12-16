n=int(input("enter n"))
num=str(n)
nn=0
for i in range(0,len(num)):
    nn=nn+(int(num[i])**(i+1))

if (n==nn):
    print(True)
else:
    print(False)
