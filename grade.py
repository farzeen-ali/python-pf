# Student Grade Analyzer
# 1) function
# 2) No of Student 
# 3) Grades list 
# 4) Marks Input
# 5) condition marks grade
# Function, user input, loop, if else

def gradeAnalyzer():
    students = int(input("Enter no of students: "))
    grades = []

    for i in range(students):
        marks = int(input("Enter marks: "))
        grades.append(marks)

    print("Student Grades: ")
    for mark in grades:
        if mark >= 90:
            print("A-1")
        elif mark >= 80:
            print("A")
        elif mark >= 70:
            print("B")
        elif mark >= 60:
            print("C")
        elif mark >= 50:
            print("D")
        elif mark < 50:
            print("F")
        else:
            print("Invalid Marks")

gradeAnalyzer()