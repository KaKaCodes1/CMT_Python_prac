#define function
# lecname=""
# unit=""
def scheduler():
    lechall=input("Enter the lecture hall\n")
    time=input("Enter the time of the day\n")
    day=input("Enter the Day\n")
    if lechall=="TH" and time=="8:00-11:00" and day=="Monday":
        lecname="Joe"
        unit="Database systems"
        flag=1
    elif lechall=="OH" and time=="2:00-5:00" and day=="Friday":
        lecname="Rachael"
        unit="Communication skills"
        flag=1
    else:
        flag=0
    if flag==1:
        print(lecname,unit)
    elif flag==0:
        print("Hall is free at that time!\n")

scheduler()