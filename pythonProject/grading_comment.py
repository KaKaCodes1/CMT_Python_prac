reg_no=int(input("Enter registration number:\t"))
name=input("Enter student's name:\t")
Gender=input("Enter student's gender:\t")
unit_name=input("Enter unit name:\t")
unit_code=input("Enter unit code:\t")
def grade(marks):

    if marks>=70 and marks<=100:
        print("Grade: A\nComment: Excellent")
    elif marks>=60 and marks<=69:
        print("Grade: B\nComment: Good")
    elif marks>=50 and marks<=59:
        print("Grade: C\nComment: Fair")
    elif marks>=40 and marks<=49:
        print("Grade: D\nComment: Pass")
    elif marks>=0 and marks<=39:
        print("Grade: E\nComment: Fail")
    else:
        print("Marks are invalid. Enter the marks again")
marks=int(input("Enter student's marks:\t"))
grade(marks)