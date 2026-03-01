# name=input("Enter employee's name:\n")
# gender=input("Enter employee's gender:\n")

def grading(grade):
    if grade=="H":
        print("Job Grade:H\tBasic Salary:12000\tHouse allowance:2000\ttraveling allowance:3000\tgross salary:17000")
    elif grade=="M":
        print("Job Grade:M\tBasic Salary:18000\tHouse allowance:0\ttraveling allowance:0\tgross salary:18000")
    elif grade=="S":
        print("Job Grade:S\tBasic Salary:60000\tHouse allowance:40000\ttraveling allowance:12000\tgross salary:112000")
    else:
        print("Invalid job grade. Kindly input the correct job type")

grade=input("Enter employee's grade:\n")
grading(grade)