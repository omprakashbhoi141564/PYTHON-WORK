a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

dis = b*b - 4*a*c

if dis > 0:
    r1 = (-b + dis**0.5) / (2*a)
    r2 = (-b - dis**0.5) / (2*a)
    print("Two real roots:", r1, "and", r2)

elif dis == 0:
    r = -b / (2*a)
    print("One real root:", r)

else:
    print("No real roots")