hours=int(input("Enter hours worked:\n"))
BS=850*hours
lunch=200
gross=BS+lunch
print("Basic Salary:\n",BS)
print("Gross Salary:\n",gross)
#Calculate tax
if gross<=1999:
    tax=gross*0
elif gross>=2000 and gross<=2999:
    tax=gross*(5/100)
elif gross>=3000 and gross<=3999:
    tax=gross*(7/100)
elif gross>=4000 and gross<=4999:
    tax=gross*(9/100)
elif gross>=5000:
    tax=gross*(11/100)
print("Tax:\n",tax)
#Calculate Net Pay
net=gross-tax
print("Net Pay:\n",net)