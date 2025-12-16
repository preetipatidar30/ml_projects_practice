def prime(n):
    if n>1:
        for i in range(2,int(n/2)+1):
            if(n%i==0):
                return False
    return True
n=int(input("Enter a number: "))
print(prime(n))