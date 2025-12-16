n=int(input("Enter a number1: "))
m=int(input("Enter a number2: "))
o=int(input("Enter a number3: "))
if(n>=m) and (n>=o):
    print(str(n)+" is the largest number")
elif(m>=n) and (m>=o):
    print(str(m)+" is the largest number")
else:
    print(str(o)+" is the largest number")