numbers = [10, 50, 30, 80, 20]

smallest = numbers[0]

for i in numbers:
    if i < smallest:
        smallest = i

print("Smallest element:", smallest)