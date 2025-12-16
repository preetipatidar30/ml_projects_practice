def prime(n):
    if n>1:
        for i in range(2,int(n/2)+1):
            if(n%i==0):
                return False
        return True
    return False

def primes(n):
    all=[]
    for i in range(2,n+1):
        if prime(i):
            all.append(i)
    return all

n=int(input("Enter a number: "))
print(primes(n))