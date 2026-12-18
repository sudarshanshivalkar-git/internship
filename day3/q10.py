a = float(input("Enter marks of subject 1: "))
b = float(input("Enter marks of subject 2: "))
c = float(input("Enter marks of subject 3: "))

avg = (a + b + c) / 3

print("Average:", round(avg, 2))

if 90 <= avg <= 100:
    print("Grade: A")
elif 80 <= avg < 90:
    print("Grade: B")
elif 70 <= avg < 80:
    print("Grade: C")
elif 60 <= avg < 70:
    print("Grade: D")
elif 0 <= avg < 60:
    print("Grade: F")
else:
    print("Invalid marks")
    