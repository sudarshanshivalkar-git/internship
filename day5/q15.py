numbers = [10, 20, 30, 20, 40, 20, 50]

num = int(input("Enter a number to remove: "))

new_list = []

for i in numbers:
    if i != num:
        new_list.append(i)

print("Updated list:", new_list)