def reve(n):
    str(n)
    a=n[::-1]
    return int(a)

def reve2(n):
    rev=0
    while(n>0):
        dig=n%10
        rev=rev*10 +dig
        n=n/10
    return rev


n=input("Enter a number: ")
print("Reverse is "+str(reve(n)))