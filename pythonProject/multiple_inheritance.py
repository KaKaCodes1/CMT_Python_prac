class Person:
    def CapturePerson(self):
        self.name=input("Enter Staff Name\n")
class Department:
    def CaptureDep(self):
        self.dep=input("Enter Department Name\n")
class Staff(Person,Department):
    def CaptureStaff(self):
        self.staffNo=input("Enter Staff Number\n")
    def viewStaff(self):
        print(self.staffNo ,self.name , self.dep)

S=Staff()
S.CapturePerson()
S.CaptureDep()
S.CaptureStaff()
S.viewStaff()