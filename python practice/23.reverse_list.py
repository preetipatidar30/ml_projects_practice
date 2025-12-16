def rev(lst):
    s=0
    e=len(lst)-1
    while s<e:
        lst[s],lst[e]=lst[e],lst[s]
        s+=1
        e-=1

n=int(input("Enter number of elements in list: "))
lst=[]
for i in range(n):
    ele=int(input())
    lst.append(ele)
print("Original list is:",lst)
rev(lst)
print("Reversed list is:",lst)
