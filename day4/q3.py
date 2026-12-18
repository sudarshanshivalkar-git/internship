def student_result(name, marks):
    print("Student Name:", name)
    print("Marks:", marks)

    if marks >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")

name = input("Enter student name: ")
marks = int(input("Enter marks: "))

student_result(name, marks)