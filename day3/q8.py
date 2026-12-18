calls = int(input("Enter number of calls: "))

if calls < 0:
    print("Invalid number of calls")
elif calls <= 100:
    bill = 200
elif calls <= 150:
    bill = 200 + (calls - 100) * 0.60
elif calls <= 200:
    bill = 200 + 50 * 0.60 + (calls - 150) * 0.50
else:
    bill = 200 + 50 * 0.60 + 50 * 0.50 + (calls - 200) * 0.40

if calls >= 0:
    print("Monthly Telephone Bill = Rs.", round(bill, 2))