import copy
a=[1,2,3,4,5]
b=copy.copy(a)
a.append(6)
b.append(7)
print(a,id(a))
print(b,id(b))

c=[1,2,[3]]
d=copy.copy(c)
c.append(4)
c[2].append(5)
print(c,id(c))
print(d,id(d))