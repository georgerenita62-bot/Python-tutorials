print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
opr = int(input("Enter your operation:"))
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

match (opr):
    case 1:
        print("Result:",a+b)
    case 2:
        print("Result:",a-b)
    case 3:
        print("Result:",a*b)
    case 4:
        if b != 0:
            print("Result:",a/b)
        else:
            print("Error: Cannot divide by zero.")
    case 5:
            print("Result:",a%b)
