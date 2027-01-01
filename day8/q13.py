class Address:
    def __init__(self, city, state):
        self.city = city
        self.state = state

class Person:
    def __init__(self, name, address):
        self.name = name
        self.address = address

    def display(self):
        print("Person Name:", self.name)
        print("City:", self.address.city)
        print("State:", self.address.state)

a1 = Address("Pune", "Maharashtra")

p1 = Person("vinayak", a1)

p1.display()