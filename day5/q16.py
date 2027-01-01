list1 = [10, 20, 30, 40, 50]
list2 = [20, 40, 60, 80, 100]

common = []

for i in list1:
    if i in list2:
        common.append(i)

print("Common elements:", common)