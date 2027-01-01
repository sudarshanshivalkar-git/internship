words = ["apple", "", "banana", "", "mango", ""]

result = list(filter(lambda x: x != "", words))

print(result)