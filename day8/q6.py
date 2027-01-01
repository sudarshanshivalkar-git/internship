class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b

c1 = Calculator()

print("Addition:", c1.add(10, 5))
print("Subtraction:", c1.subtract(10, 5))
print("Multiplication:", c1.multiply(10, 5))
print("Division:", c1.divide(10, 5))