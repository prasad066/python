a=[1,2,3,4]
b=a
b.append(10)
a.append(11)
print(a,id(a))
print(b,id(a))