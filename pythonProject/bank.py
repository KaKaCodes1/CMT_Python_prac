class bank:
    def __init__(self,b):
        self.bal= b
    def CheckBalance(self):
        print("Your bank balance is",self.bal)
#instatiate a class
amount=float(input("Enter amount to deposit\n"))
b=bank(amount)
# del b.bal
b.CheckBalance()
b.bal=20000
b.bal+=amount
b.CheckBalance()