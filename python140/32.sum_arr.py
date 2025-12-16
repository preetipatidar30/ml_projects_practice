def sum(arr):
    total=0
    for i in range(0,len(arr)):
        total=total+(arr[i])
    return total

n=int(input("enter n"))
arr=[]
for i in range (0,n):
    arr.append(int(input(" enter")))
print(sum(arr))