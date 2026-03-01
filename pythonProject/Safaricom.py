BS=float(input("Enter the basic salary:\n"))
overtime=int(input("Enter the overtime hours worked:\n"))
if overtime>=1 and overtime<=50:
    overtime_pay=overtime*300
if overtime>50:
    overtime_pay = (50*300)+((overtime-50)*350)
gross=BS+overtime_pay
print("Gross Pay:\n",gross)
#Calculate PAYE
#note:you can make work easier by using the decimal format of percentages!!!
if gross>=50001:
    PAYE=gross*(14/100)
elif gross>=40000 and gross<=49999:
    PAYE=gross*(12/100)
elif gross>=35000 and gross<=39999:
    PAYE=gross*(11/100)
elif gross>=25000 and gross<=34999:
    PAYE=gross*(8/100)
elif gross>=16000 and gross<=24999:
    PAYE=gross*(5/100)
elif gross>=9500 and gross<=15999:
    PAYE=gross*(3/100)
elif gross<9500:
    PAYE=gross*0
print("PAYE:\n",PAYE)
#Defining the constants
nssf=80.00
nhif=200.00
service_charge=100.00
#Calculate Net Pay
net=gross-(PAYE+nssf+nhif+service_charge)
print("Net Pay:\n",net)
#Display in tabular
print("Gross Pay,PAYE,Net Pay")
print(gross,PAYE,net)