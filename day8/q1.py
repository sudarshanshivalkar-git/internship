#Q1.Create a class Person with attributes: name and age.
#Create an object and print its details.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Rahul", 20)

print(f"Name : {p1.name}")
print(f"Age  : {p1.age}")