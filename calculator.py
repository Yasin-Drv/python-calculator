def calculator():
    number1 = float(input("enter first number: "))
    operation = input("Enter the operation ( + , - , * , / ): ")
    number2 = float(input("enter the second number: "))

    if operation == "+":
        result = number1 + number2

    elif operation == "-":
        result = number1 -  number2

    elif operation == "*":
        result = number1 * number2

    elif operation == "/":
        if number2 == 0:
            print("Did you study your lessons")
        result = number1 / number2

    else:
        print("PLEASE ENTER A OPERATION")
        return

    print(f"Result =, {result:.2f}")

calculator()



