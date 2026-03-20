class C1:
    def addition(self,a,b):
        print(f"Addition:{a}+{b}=",a+b)

class C2:
    def subtraction(self,a,b):
        print(f"subtraction:{a}-{b}=",a-b)

class C3:
     def multiplication(self,a,b):
        print(f"multiplication:{a}*{b}=",a*b)   

class C4:
    def division(self, a, b):
        if b != 0:
            print(f"Division: {a} / {b} = {a/b}")
        else:
            print("Error: Division by zero is not allowed.")

class Derived (C1,C2,C3,C4):
            pass
data1=int(input ("Enter the data1:"))
data2=int(input ("Enter the data2:"))
O = Derived()

O.addition(data1, data2)
O.subtraction(data1, data2)
O.multiplication(data1, data2)
O.division(data1, data2)

