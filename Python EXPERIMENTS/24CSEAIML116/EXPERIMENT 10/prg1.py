class Employee:
    def __init__(self, empid, name, basic_pay):
        self.empid = empid
        self.name = name
        self.basic_pay = basic_pay
        self.ta= 0
        self.da= 0
        self.gross_pay =0.0
    def calc(self):
        self.ta=0.10*self.basic_pay
        self.da=0.40*self.basic_pay
        self.gross_pay =self.basic_pay + self.ta + self.da
    
    def disp(self):
        print("Employee ID:",self.empid)
        print("Name:", self.name)
        print("Basic Pay:", self.basic_pay)
        print("Travel Allowance (TA):", self.ta)
        print("Dearness Allowance (DA):", self.da)
        print("Gross Pay:", self.gross_pay)
        
    def __del__(self):
        print(f"Deleted Employee:{self.name}ID: {self.empid}")


emp1 = Employee(101, "Ligand", 50000)
emp1.calc()
emp1.disp()

        
