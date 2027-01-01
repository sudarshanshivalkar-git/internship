class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def fahrenheit(self):
        return (self.celsius * 9/5) + 32

t1 = Temperature(25)

print("Celsius:", t1.celsius)
print("Fahrenheit:", t1.fahrenheit())