def largearr(arr):
    maxi=arr[0]

    for i in range (0,len(arr)):
          
          if(maxi<arr[i]):
               maxi=arr[i]
    return maxi

n=int(input("enter no of element"))
arr=[]
for i in range(0,n):
     arr.append(int(input("enter ele")))

print(largearr(arr))
