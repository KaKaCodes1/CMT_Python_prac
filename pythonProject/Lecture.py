hall=input("Enter lecture hall:\t")
time=input("Enter time:\t")
day=input("Enter day:\t")
if hall=="TH Lab A" and time=="11:00-2:00" and day=="Tuesday":
    print("Resource is not free\n Database Systems by Lecturer Joe will be on")
elif hall=="TH Lab A" and time=="2:00-5:00" and day=="Wednesday":
    print("Resource is not free\n Operating Systems by Lecturer Phil will be on")
elif hall=="TH Lab B" and time=="11:00-2:00" and day=="Friday":
    print("Resource is not free\n Logic Programming by Lecturer Christina will be on")
else:
    print("Resource is free")