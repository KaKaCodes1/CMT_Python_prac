class A:
    def __init__(s):
        print("constructor of base class")
class B(A):
    def __init__(s):
        A.__init__(s)
        # super().__init__()
        print("constructor of Derived class")
b=B()
