list1=[x**2 for x in range(1,6) if x%2==0]
print(list1)
#lambda function
sqr=lambda x:x**2
print(sqr(5))
list2=[sqr(x) for x in range (0,6)]
print(list2)
#map function
list3=list(map(lambda x:x**2,range(6)))
print(list3)
#zip fuct
list4=['a','b','c']
list5=[1,2,3]
zipped=list(zip(list4,list5))
print(zipped)
#enumerate function
for index,value in enumerate(list5):
    print(f"index:{index},value:{value}")
