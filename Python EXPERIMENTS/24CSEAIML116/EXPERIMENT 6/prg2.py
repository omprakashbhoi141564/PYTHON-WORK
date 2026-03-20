d1 = {"a":1,"b":2,"c":3}
d2 = {}
for k in d1:
    d2[d1[k]]=k
print(d1)
print(d2)