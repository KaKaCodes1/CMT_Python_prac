
# student_no=int(input("Enter Student Number:\t"))
# student_name=input("Enter Student Name:\t")
# unit_name=input("Enter Unit Name:\t")
# unit_code=input("Enter Unit Code:\t")

CAT=int(input("Enter CAT Mark:\t"))
EXAM=int(input("Enter EXAM Mark:\t"))
final=CAT+EXAM
if final>=70 and final<=100:
    print("Grade:\t"+"A")
elif final>=60 and final<=69:
    print("Grade:\t"+"B")
elif final>=56 and final<=59:
    print("Grade:\t"+"C")
elif final>=50 and final<=55:
    print("Grade:\t"+"D")
elif final<50:
    print("Grade:\t"+"E")
else:
    print("Kindly marks shd not be more than 100")