class Student:
    def __init__(self, name):
        self.name = name

class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display(self):
        for student in self.students:
            print("Student Name:", student.name)

s1 = Student("vinayak")
s2 = Student("sudarshan")
s3 = Student("ram")

c1 = Classroom()

c1.add_student(s1)
c1.add_student(s2)
c1.add_student(s3)

c1.display()