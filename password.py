password=(input("Enter the password:"))
if(len(password)<8):
    print("Too short")
elif(password.isalpha() or password.isdigit()):
    print("Weak password")
else:
    print("Strong password")