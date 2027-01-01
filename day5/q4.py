numbers = [10, 50, 30, 80, 20]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest element:", largest)
