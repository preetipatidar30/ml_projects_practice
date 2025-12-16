from collections import OrderedDict

dict1=OrderedDict([('a',1),('b',2)])
dict2=OrderedDict([('c',3)])
dict2.update(dict1)
print(dict2)
list1=[1,2,3,4,'a',"apple"]
print(list1)
list1.insert(0,'first')
print(list1)
list1.append('last')
print(list1)
list1.remove('a')
print(list1)
list1.pop(0)
print(list1)
list1.reverse()
print(list1)
