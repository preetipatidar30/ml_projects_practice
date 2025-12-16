def sum_cub(n):
    total=0
    for i in range(0,n+1):
        total= total+ (i**3)
    return total

n=int(input("enter n :"))
print(sum_cub(n))