class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order(Product):
    def __init__(self, name, price):
        super().__init__(name, price)
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def total_amount(self):
        total = 0
        for product in self.products:
            total += product.price
        return total


# Creating order
o = Order("Order 1", 0)

# Adding products
o.add_product(Product("Laptop", 50000))
o.add_product(Product("Mouse", 500))
o.add_product(Product("Keyboard", 1000))

# Calculating total amount
print("Total Order Amount:", o.total_amount())