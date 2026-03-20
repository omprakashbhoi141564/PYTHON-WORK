import math
a=int(input("enter 1st no."))
b=int(input("enter 2nd no."))
c=int(input("enter 3rd no."))
gcd_result=math.gcd(a,math.gcd(b,c))
print("GCD=",gcd_result)