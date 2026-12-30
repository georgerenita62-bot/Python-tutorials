n=int(input("Enter the number:"))
if(n==0):
    print("Zero")
elif( n>0):
    if(n%2==0):
        print("Positive Even Number")
    else:
        print("Positive Odd Number")
else:
    print("Negative Number")
