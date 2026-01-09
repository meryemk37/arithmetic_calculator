#calculator

print("+ - / *")
operation = (input("Please choose an operation: "))
if operation == "+" or operation == "-" or operation == "/" or operation == "*":
    try: 
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))

        if operation == "+":
            result = first  + second
            print("Result = "  , result)
        elif operation == "-":
            result = first - second
        elif operation == ("*"):
            result = first * second
            print("Result = "  , result)
        elif operation == "/":
            if second == 0:
                print("Cannot divide by zero!")
            else:
                result = first / second
                print("Result = "  , result)
    except:
      print("Wrong input")
else:
    print("Wrong input")