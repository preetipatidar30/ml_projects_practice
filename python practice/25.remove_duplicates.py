def nodup(lst):
    res=[]
    for i in lst:
        if i not in res:
            res.append(i)
    return res



n=int(input("Enter number of elements in list: "))
lst=[]
for i in range(n):
    ele=int(input())
    lst.append(ele)
print(lst)
print("List after removing duplicates:",nodup(lst))
