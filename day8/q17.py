class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def total_price(self):
        total = 0
        for item in self.items:
            total += item.price
        return total

i1 = Item("Book", 200)
i2 = Item("Pen", 50)
i3 = Item("Bag", 500)

c1 = Cart()

c1.add_item(i1)
c1.add_item(i2)
c1.add_item(i3)

print("Total Price:", c1.total_price())