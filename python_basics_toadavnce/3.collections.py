from collections import Counter,namedtuple,defaultdict,deque
list1 = [1,2,3,4,4,5,22,2,2,4,5,1,2,2,3,5]
count=Counter(list1)
print(count)
cccc=defaultdict(int)
for n in list1:
    cccc[n]+=1
print(cccc)
#deque
dq=deque()
dq.append(1)
dq.append(2)
dq.append(5)
print(dq)
dq.appendleft(0)
print(dq)

dq.pop()
print(dq)
dq.popleft()
print(dq)