P=int(input("Enter Principle:\n"))
n=int(input("Enter the duration in years:\n"))
R=16
A=float(P*(1+(R/100))**n)
print("The Amount to be earned is:\n",A)