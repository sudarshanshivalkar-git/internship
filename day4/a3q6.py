def check_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

num = int(input("Enter a number: "))

result = check_number(num)

print("Number is:", result)