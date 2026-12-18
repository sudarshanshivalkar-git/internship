def show_details(name, age, city):
    print("Name:", name)
    print("Age:", age)
    print("City:", city.upper())

    if age < 18:
        print("Minor")
    elif age < 60:
        print("Adult")
    else:
        print("Senior Citizen")


name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

show_details(name, age, city)