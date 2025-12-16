def dup(n):
    a=[]
    for i in n:
        if i not in a:
            a.append(i)
    return a