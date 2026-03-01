#create a tuple
fruits=tuple(("Mangoes", "Apples", "Bananas", "Grapes"))
print(fruits)
# searchvar=input("Enter a value to search \n")
# if searchvar in fruits:
#     print("Item exists!")
# else:
#     print("Item does not exist!!")

#count the total items in a tuple
#print("Total items in the tuple\t",int(len(fruits)))

#2nd item
print(fruits[1])

#3rd item using -ve indexing
print(fruits[-2])

#2nd & 3rd item
print(fruits[1:3])

#2nd to last item
print(fruits[1:])

#3rd item to first
print(fruits[:3])

mypc=("Hp", "16 GB RAM", "500GB HDD", "200,000")
#convert tuple to a list
mylist=list(mypc)
#modify the list
mylist.insert(1,"Icore 7,gen 12")
#convert back to tuple
mypc=tuple(mylist)
print(mypc)
