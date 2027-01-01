numbers = [10, -20, 30, -40, 50]

positive = 0
negative = 0

for i in numbers:
    if i > 0:
        positive += 1
    elif i < 0:
        negative += 1

print("Total positive numbers:", positive)
print("Total negative numbers:", negative)