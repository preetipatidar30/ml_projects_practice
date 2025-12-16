n=str(input("Enter a string: "))
l=0
r=len(n)-1
flag=1
while(l<r):
    if(n[l]!=n[r]):
        flag=0
        break
    l+=1
    r-=1

if flag==1:
    print("Palindrome")
else:
    print("Not a palindrome")