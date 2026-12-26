class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart(Item):
    def __init__(self, name, price):
        super().__init__(name, price)
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def total_price(self):
        total = 0
        for item in self.items:
            total += item.price
        return total


# Creating cart
c = Cart("Laptop", 50000)

# Adding items
c.add_item(Item("Mouse", 500))
c.add_item(Item("Keyboard", 1000))
c.add_item(Item("Monitor", 10000))

# Display total
print("Total Price:", c.total_price())