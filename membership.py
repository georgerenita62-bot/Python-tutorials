items=[1, 2, 3, 4, 5]
print("Items:",items)
print("Length of items:",len(items))
target=int(input("Give me the target item:"))
if(target in items):
    print("Found")
else:
    print("Not Found")
