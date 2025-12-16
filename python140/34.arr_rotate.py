def rot(arr,n ):
    r= len(arr) %n
    m=len(arr)-1
    for i in range (0,r/2):
        arr[i],arr[r-i]=arr[r-i],arr[i]
    for i in range (r,m+r/2):
        arr[i],arr[m-r]=arr[m-r],arr[i]
    for i in range (0,m/2):
        arr[i],arr[r-i]=arr[r-i],arr[i]
    
