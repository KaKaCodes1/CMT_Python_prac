# x="rest"
# print(f"print test of the use of f: {x}")
class person:
    def read(self):
        self.name=input("Enter Person's name\n")
        self.weight=input("Enter Person's weight\n")
        self.height = input("Enter Person's height\n")
        self.gender = input("Enter Person's gender\n")
    def write(self):
        #display class variable
        print(self.name,self.weight,self.height,self.gender)
P=person()
P1=person()
#call read and write methods
print("Object 1\n")
P.read()
P.write()
print("Object 2\n")
P1.read()
P1.write()