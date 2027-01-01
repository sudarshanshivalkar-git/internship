class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display(self):
        for employee in self.employees:
            print("Employee Name:", employee.name)
            print("Salary:", employee.salary)

e1 = Employee("vinayak", 30000)
e2 = Employee("sudarshan", 40000)
e3 = Employee("ram", 50000)

c1 = Company()

c1.add_employee(e1)
c1.add_employee(e2)
c1.add_employee(e3)

c1.display()
