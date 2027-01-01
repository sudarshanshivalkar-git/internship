numbers = [10, 15, 20, 25, 30, 35, 40]

even_numbers = []

for i in numbers:
    if i % 2 == 0:
        even_numbers.append(i)

print("Even numbers:", even_numbers)