class Battery:
    def __init__(self, capacity):
        self.capacity = capacity

class Mobile:
    def __init__(self, brand, battery):
        self.brand = brand
        self.battery = battery

    def display(self):
        print("Mobile Brand:", self.brand)
        print("Battery Capacity:", self.battery.capacity, "mAh")

b1 = Battery(5000)

m1 = Mobile("Samsung", b1)

m1.display()