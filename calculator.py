a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
opr=input("Enter the operator:")
if (opr=="+"):
    {
    print("Sum:",a+b)
    }
elif(opr=="-"):
    {
        print("Subtraction:",a-b)
    }
elif(opr=="*"):
    {
        print("Multiplication:",a*b)
    }
elif(opr=="/"):
    {
        print("Division:",a/b)
    }
elif(opr=="%"):
    {
        print("Modulus:",a%b)
    }
else:{
    print("Invalid operator")
}