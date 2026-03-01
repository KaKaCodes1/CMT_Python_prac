
class person:
    def __init__(self):
        self.name=""
        self.bal=0
        self.accBranch=""

    def addCustomer(self):
        self.name=input("Enter customer name\n")
        self.accNo = input("Enter account number\n")
        self.accBranch = input("Enter account branch\n")

class bank(person):
    def __init__(self):
        person.__init__(self)
        self.bal=0
    def deposit(self):
        self.depo=float(input("Enter the amount you want to deposit\n"))
        self.bal +=self.depo
        print(f"Deposit of {self.depo} successful. New balance: {self.bal}")

    def withdraw(self):
        self.withdrawal=float(input("Enter the amount you want to withdraw\n"))
        if (self.bal-36)<200:
            print("Withdrawal is unsuccessful")
        else:
            self.bal=self.bal-(self.withdrawal+36)
            print(f"Withdrawal for {self.withdrawal} was successful")
    def checkBalance(self):
        print("transaction fee is sh36")
        print("Your balance is ", self.bal)
        self.bal-=36
        print(f"Your balance is {self.bal} after deduction of the transaction fee")
    def exitMenu(self):
        print("You are exiting the bank application. Goodbye!")
        exit()

P=bank()
menu=True
while True:
    print("Bank Application")
    print("1.Register")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Check Balance")
    print("5.Exit")

    x=int(input("which service do you require\n"))

    if x==1:
        P.addCustomer()
    elif x==2:
        P.deposit()
    elif x==3:
        P.withdraw()
    elif x==4:
        P.checkBalance()
    elif x==5:
        P.exitMenu()
    else:
        print("Invalid option!")





