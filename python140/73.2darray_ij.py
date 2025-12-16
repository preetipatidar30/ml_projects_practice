n=int(input("Enter number of rows: "))
m=int(input("Enter number of columns: "))
arr_ij=[[0 for i in range(m)]for j in range(n)]
print(arr_ij)
for i in range(n):
    for j in range(m):
        arr_ij[i][j]=i*j

print(arr_ij)
