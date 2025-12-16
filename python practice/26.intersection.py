def result(lst1,lst2):
    res=[]
    i=0
    j=0
    while i<len(lst1) and j<len(lst2):
        if lst1[i]<lst2[j]:
            i+=1
        elif lst1[i]>lst2[j]:
            j+=1
        else:
            res.append(lst1[i])
            i+=1
            j+=1
    while i<len(lst1):
        if lst1[i] not in res:
            res.append(lst1[i])
        i+=1
    while j<len(lst2):
        if lst2[j] not in res:
            res.append(lst2[j])
        j+=1
    return res


n=int(input("Enter number of elements in first list: "))
lst=[]
for i in range(n):
    el=int(input())
    lst.append(el)
print("First list is:",lst)
m=int(input("Enter number of elements in second list: "))
lst2=[]
for i in range(m):
    el=int(input())
    lst2.append(el)
print("Second list is:",lst2)

print("Intersection of two lists is:",result(lst,lst2))
