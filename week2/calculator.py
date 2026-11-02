x = input("Input first number:")
y = input("Input second number:")
if not x.isdigit():
    print("Invalid Number")
else:
    x = int(x)

if not y.isdigit():
    print("Invalid Number")
else:
    y = int(y)


operator = input("Input Operation: ")
#if not isinstance(x, int):
#    print("Input number:")

if operator == "+":
    sum = x + y
    print("Result:", sum)
elif operator == "-":
    sub = x - y
    print("Result:", sub)
elif operator == "*":
    mult = x * y
    print("Result:", mult)
elif operator == "/":
    if x == 0 or y == 0:
        print("Cannot divide by zero")
    else:
        div = x/y
        print("Result:", div)
else:
    print("Invalid Operator")
