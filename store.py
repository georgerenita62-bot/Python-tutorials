shop={"apple": 5, "banana": 3, "orange": 7}
item=input("Enter the item you want to buy:")
if(item in shop):
    print("In stock")
elif(item not in shop):
    print("Out of stock")
