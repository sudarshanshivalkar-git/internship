words = ["apple", "cat", "banana", "dog", "mango", "hi"]

result = list(filter(lambda x: len(x) > 4, words))

print(result)