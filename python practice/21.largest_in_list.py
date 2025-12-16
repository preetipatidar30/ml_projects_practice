def largest(lst):
    if len(lst)==0:
        return "List is empty"
    max=lst[0]
    for i in lst:
        if i>max:
            max=i
    return max
n= int(input("Enter number of elements in list: "))
lst=[]
for i in range(n):
    ele=int(input())
    lst.append(ele)


print(lst)
print("Largest element in the list is:",largest(lst))


