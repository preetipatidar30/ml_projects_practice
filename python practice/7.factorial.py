n=int(input("Enter a number: "))
if n==1 or n==0:
    print("Factorial is 1")
else:
    fact=1
    for i in range(1,n):
        fact=fact*((i+1))
    print("Factorial is "+str(fact))
