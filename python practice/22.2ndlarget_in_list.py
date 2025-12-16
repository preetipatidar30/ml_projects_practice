def lar_2nd(lst):
    first=second=float('-inf')
    for i in lst:
        if i>first:
            second=first
            first=i
        elif i>second and i!=first:
            second=i
    if second==float('-inf'):
        return "No second largest element"
    else:
        return second
n=int(input("enter no. of element"))
lst=[]
for i in range(n):
    m=int(input())
    lst.append(m)
print("second largest : ", lar_2nd(lst))


