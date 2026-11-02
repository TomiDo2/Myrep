a = int(input("Enter first number:", ))
operator = input("Enter Operation:", )
b = int(input("Enter second number:", ))
if operator == "+":
    Result = a + b
    print(Result)
elif operator == "-":
    Result = a - b
    print(Result)
elif operator == "*":
    Result = a * b
    print(Result)
elif operator == "/":
    if a == 0 or b == 0:
        print("Cannot divide by zero")
    else:
        Result = a / b
        print(Result)
else:
    print("Invalid operator")

