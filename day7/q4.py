celsius = [10, 20, 30, 40, 50]

fahrenheit = list(map(lambda x: (x * 9/5) + 32, celsius))

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)