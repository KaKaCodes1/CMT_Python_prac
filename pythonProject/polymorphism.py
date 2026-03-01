# A simple Python function to demonstrate method overloading in python
def add(a, b, c = 0):
 return a + b + c
# Driver code
print(add(7,9))
print (add (7, 5, 1))

#perameter
class shapes:
 def __init__(self):
  self.length=int(input("Enter length\n"))
  self.width = int(input("Enter width\n"))
 def perimeter(self):
  pass

class square(shapes):
 def __init__(self):
  pass
 def perimeter(self):
  self.length=int(input("Enter length\n"))
  print("Perimeter\n",4*self.length)

class rectangle(shapes):
 def __init__(self):
  shapes.__init__(self)
 def perimeter(self):
  print("Perimeter\n", 2*(self.length+self.width))

s=square()
s.perimeter()
r=rectangle()
r.perimeter()




