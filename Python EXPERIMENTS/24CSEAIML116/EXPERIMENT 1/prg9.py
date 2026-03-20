#Without
a=int(input("enter your marks: "))
b=int(input("enter your marks: "))
print(a,b)
a=a+b
b=a-b
a=a-b
print(a,b)

#With
a=int(input("enter your marks: "))
b=int(input("enter your marks: "))
print(a,b)
c=a
a=b
b=c
print(a,b)