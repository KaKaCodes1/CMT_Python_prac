time=input("Enter Time of travel:\n")
destination=input("Enter Your Destination:\n")
if time=="11:00" and destination=="Voi":
    print("RegNo:KBZ 009z\tDeperture Time:11:00\tDestination:Voi\tArrival Time:12:00")
elif time=="9:00" and destination=="Kisumu":
    print("RegNo:KBX 100x\tDeperture Time:9:00\tDestination:Kisumu\tArrival Time:12:00")
elif time=="8:00" and destination=="Mombasa":
    print("RegNo:KAQ 998y\tDeperture Time:8:00\tDestination:Mombasa\tArrival Time:2:00")
else:
    print("There are no available vehicles headed to your destination at that time.")