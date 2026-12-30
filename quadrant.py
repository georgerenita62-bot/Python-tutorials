x=float(input("Enter the x coordinate:"))
y=float(input("Enter the y coordinate:"))
if(x==0 and y==0):
    print("Origin")
elif(x==0):
    print("Y axis")
elif(y==0):
    print("X axis")
elif(x>0 and y>0):
    print("Quadrant 1")
else:
    print("Other quadrants")