num = int(input("Enter a 4-digit number: "))

if 1000 <= num <= 9999:
    a = num // 1000
    b = (num // 100) % 10
    c = (num // 10) % 10
    d = num % 10

    print("Face values:", a, b, c, d)

    print("Place values:")
    print(a * 1000)
    print(b * 100)
    print(c * 10)
    print(d * 1)

    reverse = d * 1000 + c * 100 + b * 10 + a

    print("Reverse number:", f"{reverse:04d}")
else:
    print("Please enter a 4-digit number")