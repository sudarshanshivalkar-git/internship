words = ["cat", "apple", "dog", "banana", "hi", "mango"]

filtered = filter(lambda x: len(x) > 3, words)

result = list(map(str.upper, filtered))

print(result)
