class person:
    def __init__(self,name,age,weight,height):
        self.name=input("Enter name\n")
        self.age = input("Enter age\n")
        self.weight = float(input("Enter weight\n"))
        self.height = float(input("Enter height\n"))
    def display(self):
        print("name:\t",self.name)
        print("age:\t", self.age)
        print("weight:\t", self.weight)
        print("height:\t", self.height)

P1=person(name="",age="",weight="",height="")
P1.display()
