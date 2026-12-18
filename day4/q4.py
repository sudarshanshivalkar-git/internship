def calculate_salary():
    basic = float(input("Enter basic salary: "))

    hra = basic * 0.20
    da = basic * 0.10

    gross_salary = basic + hra + da

    if gross_salary > 50000:
        bonus = gross_salary * 0.05
    else:
        bonus = gross_salary * 0.02

    final_salary = gross_salary + bonus

    print("Basic Salary:", basic)
    print("HRA:", hra)
    print("DA:", da)
    print("Gross Salary:", gross_salary)
    print("Bonus:", bonus)
    print("Final Salary:", final_salary)


calculate_salary()