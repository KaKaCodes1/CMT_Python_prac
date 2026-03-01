class Product:
    def __init__(self):
        self.price=0.0
    def capture(self):
        self.name=input("Enter product name:\n")
        self.code=input("Enter product code:\n")
        self.description=input("Enter product description:\n")
class ProductType(Product):
    def __init__(self):
        Product.__init__(self)
        self.price=0.0

    def capture2(self):
        self.price=float(input("Enter product price:\n"))
        self.category=input("Enter product category:\n")
    def search(self):
        self.maxprice=float(input("Enter product maximum price:\n"))
        self.minprice=float(input("Enter product minimum price:\n"))
        self.searchcat=input("Enter product category to search:\n")
        if float(self.maxprice)==float(self.price) or float(self.minprice) ==float(self.price) and self.searchcat==self.category:
            print("Product available")
            print(self.name, self.price, self.description)
        else:
            print("Product not available")
    def leave(self):
        print("You are leaving now bye!")
        exit()


P=ProductType()
menu=True
while True:
    print("***********************************************************")
    print("Product Catalogue")
    print("\t1.Add new product")
    print("\t2.Search Product")
    print("\t3.Exit")

    x=int(input("Enter the service needed [1-3]:\n"))

    if x==1:
        P.capture()
        P.capture2()
    elif x==2:
        P.search()
    elif x==3:
        P.leave()
    else:
        print("Error enter again!")
