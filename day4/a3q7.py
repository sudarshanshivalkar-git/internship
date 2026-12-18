def leap_year(year):
    if year % 400 == 0:
        return "Leap Year"
    elif year % 4 == 0 and year % 100 != 0:
        return "Leap Year"
    else:
        return "Not a Leap Year"

year = int(input("Enter a year: "))

result = leap_year(year)

print(result)