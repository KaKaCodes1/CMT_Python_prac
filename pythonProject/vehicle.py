
def travel(time,des):
    if time=="10:00" and des=="Voi":
        vregno="KBK 202"
        atime="5:00 pm"
        fare=2000.00
        flag=1
    elif time=="2:00" and des=="Kisumu":
        vregno="KAT 208"
        atime="11:00 pm"
        fare=3000.00
        flag=1
    else:
        flag=0
    #determine value of flag
    if flag==1:
        print("Bus found!\n")
        print(vregno, atime, fare)
    if flag==0:
        print("Bus not found!")

time=input("Enter Time of travel:\n")
des=input("Enter Your Destination:\n")
travel(time,des)