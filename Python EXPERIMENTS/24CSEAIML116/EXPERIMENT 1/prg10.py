a=int(input("enter side a:"))
b=int(input("enter side b:"))
c=int(input("enter side c:"))
peri=a+b+c
s=peri/2
area=(s*(s-a)*(s-b)*(s-c)*0.5)
print("Area:",area)
print("Perimeter:",peri)
