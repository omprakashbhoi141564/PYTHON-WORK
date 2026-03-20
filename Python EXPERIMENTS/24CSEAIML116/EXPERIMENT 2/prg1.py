p=float(input("Enter principal amount"))
t=float(input("Enter rate of interest"))
r=float(input("Enter time (in year)"))
SI=(p*t*r)/100
print("the simple interest is",SI)
amount=p*((1+r/100)**t)
CI=amount-p
print("the compound interest is",CI)