num1 = float(input("Enter first number"))
num2 = float(input("Enter second number"))


operation_choice = input("Enter the operation :(+, -, /, *)")

if operation_choice == "+":
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")

elif operation_choice == "-":
    result = num1 - num2
    print(f"Result: {num1} - {num2} = {result}")

elif operation_choice == "*":
    result = num1 * num2
    print(f"Result: {num1} * {num2} = {result}")

elif operation_choice == "/":
    if num2 == 0:
        print("Error! You cannot divide by zero")
    else:
        result = num1 / num2
        print(f"Result: {num1} / {num2} = {result}")

else:
    print("Invalid operation!, please use +,-,* or /")
