import copy
a=[1,2,[3,4]]
b=copy.deepcopy(a)
a.append(5)
a[2].append(6)
print(a,id(a))
print(b,id(b))