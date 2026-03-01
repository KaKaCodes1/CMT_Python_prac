#program for getting a student's final score
cat=int(input("Enter CAT marks:\n"))
exam=int(input("Enter EXAM marks:\n"))
finalscore=cat+exam
if finalscore <=49:
    print("YOU HAVE FAILED!!!")
else:
    print("YOU HAVE PASSED!!!")