#arbitrary arguements
def grades(*grade):
    print("Third grade:",grade[2])
#call the function
grades("A","B","C","D","E","F")

def myname(sname,oname):
    print(f"Full names: {sname} {oname}")
myname(oname="King",sname="Kaka")

def myCountry(name,country="Kenya"):
    print("I am "+name+" and I am from "+country)
myCountry("Jane","Sudan")
myCountry("Jake","Uganda")
myCountry("Hamisi")

def my_name(myName):
 print("Name is:\t" + myName)
my_name("joel")
my_name("jerry")
my_name("cynthia")

def my_name(MyName):
    print("My name is "+MyName)
my_name("Julie")
my_name("Julia")
my_name("June")