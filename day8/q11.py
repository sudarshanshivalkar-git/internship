class Engine:
    def __init__(self, power):
        self.power = power

class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

    def display(self):
        print("Car Brand:", self.brand)
        print("Engine Power:", self.engine.power)

e1 = Engine(150)

c1 = Car("Toyota", e1)

c1.display()