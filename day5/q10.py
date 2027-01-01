numbers = [10, 20, 30, 20, 40, 20, 50]

num = int(input("Enter a number: "))

count = 0

for i in numbers:
    if i == num:
        count += 1

print("Frequency of element:", count)