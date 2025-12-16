n=str(input("enter string"))
digi=0
char=0
for i in n:
    if i.isdigit():
        digi=digi+1
    elif i.isalpha():
        char=char+1
print("n of digi :",digi ," n of char :",char)