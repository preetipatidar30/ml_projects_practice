n=str(input("Enter a string: "))

s=""
for i in range(len(n)):
    s=n[i]+s

d="" 
for i in range(len(n)-1,0,-1):
    d=d+n[i]


print("Reversed string is "+s)