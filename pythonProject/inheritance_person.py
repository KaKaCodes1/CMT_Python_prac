class Person:
    def capture(self):
        self.name=input("Enter Person's Name\n")
        self.gender = input("Enter Person's Gender\n")
        self.height = input("Enter Person's Height\n")
        self.weight = input("Enter Person's Weight\n")

#Inheritance
class Student(Person):
    def registration(self):
        self.regno=input("Enter Student registration number\n")
        self.depertment = input("Enter Student department\n")
    def ViewPerson(s):
        print(s.regno ,s.name ,s.depertment ,s.gender ,s.height ,s.weight)

#Creating objects
s=Student()
s.capture()
s.registration()
s.ViewPerson()