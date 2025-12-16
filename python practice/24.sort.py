def sortt(lst):
    for i in range(len(lst)):
        for j in range(i+1,len(lst)):
            if lst[i]>lst[j]:
                lst[i],lst[j]=lst[j],lst[i]
    return lst


n=int(input("Enter number of elements in list: "))
lst=[]
for i in range(n):
    el=int(input())
    lst.append(el)
print("Original list is:",lst)
sorted_lst=sorted(lst)
print("Sorted list is:",sorted_lst)
print("Sorted list using custom function is:",sortt(lst))