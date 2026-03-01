class sample:
    count=5
    def read(self):
        self.x=int(input("Enter value for X\n"))
    def display(self):
        print("Value of x=",self.x)
s1=sample()
s2=sample()
print("Properties for S1\n")

s1.read()
print("Value of count",+s1.count)
s1.display()
print("Properties for S2\n")

s2.read()
print("Value of count",+s2.count)
print("Value of x",+s2.x)