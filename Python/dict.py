products={"Code":"P001","Name":"Fridge","Price":90000.00,"Quantity":5,"ExpiryDate":"30/10/2024"}

print(products["Price"])
print(products.get("Code"))

#display all the keys
print(products.keys())
#get all the values
print(products.values())
#get keys and values
print(products.items())

# #add a new key
products["Reorderlevel"]=3
# #change value of price
# products["Price"]=120000.00
# #change value of quantity
# products.update({"Quantity":10})
# #removing price
# products.pop("Price")
# #removing quantity
# del products["Quantity"]
# #removing last item
# products.popitem()

print(products)