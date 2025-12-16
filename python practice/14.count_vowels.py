n= str(input("Enter a string: "))
vowels='aeiouAEIOU'
count=0
for i in range(len(n)):
    if n[i] in vowels:
        count+=1
print("Number of vowels are "+str(count))