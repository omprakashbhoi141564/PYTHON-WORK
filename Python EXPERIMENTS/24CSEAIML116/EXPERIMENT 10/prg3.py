class Product:
    def __init__(self, pid, name, price, qty):
        self.prod_id = pid
        self.prod_name = name
        self.prod_price = price
        self.qty = qty
        self.total_amount = 0

    def calculate_total(self):
        self.total_amount = self.prod_price * self.qty

    def disp(self):
        print("ID:", self.prod_id)
        print("Name:", self.prod_name)
        print("Price:", self.prod_price)
        print("Quantity:", self.qty)
        print("Total Amount:", self.total_amount)


# Corrected object creation with 4 arguments
P = Product(101, "pers", 105, 2)
P.calculate_total()
P.disp()

