numbers = [5, 10, 15, 20, 25, 30, 8]

filtered = filter(lambda x: x > 10, numbers)

result = list(map(lambda x: x * 2, filtered))

print(result)