#list-mutable,mixed datatypes,orederd , allows duplicates
list1=[1,2.5,"hello",2,3,4,5,1,11]
#tuple-immutable,fixedsize,ordered,allows duplicates
tuple1=(1,2.5,"hello",True)
print(tuple1)
#set-mutable,unordered, no duplicates
set1={1,2,3,1,45,5,3}#one no.one occurance will be stored
print(set1)
#list to set
set2=set(list1)
print(set2)
tuple1=(1,2.5,"hello",True)
print(tuple1)
#dictionary-mutable,unordered,key-value pairs,no duplicate keys
nums = [1, 2, 2, 3, 3, 3]
count = {}

for n in nums:
    count[n] = count.get(n, 0) + 1  # .get avoids key error

print(count)

