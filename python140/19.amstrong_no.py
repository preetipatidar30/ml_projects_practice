n=int(input('enter no.'))
a=str(n)
p=len(a)
temp=0
nn=n
while nn>0:
    d=nn%10
    nn=nn//10
    temp=d**p+ temp

if (temp==n):
    print(True)
else:
    print(False)

