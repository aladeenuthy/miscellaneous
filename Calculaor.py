operation = int(input("Please select a operation(1 for addition,2 for subtraction, 3 for multiplication,"
                      "4 for division): "))


def add(num1, num2):
    return num1 + num2


def sub(num1, num2):
    return num1 - num2


def div(num1, num2):
    return num1 / num2


def multiply(num1, num2):
    return num1 * num2


a = float(input("Input first number to perform operation on: "))
b = float(input("Input second number to perform operation on: "))

if operation == 1:
    print(f"Answer = {add(a, b)}")
elif operation == 2:
    print(f"Answer = {sub(a, b)}")
elif operation == 3:
    print(f"Answer = {div(a, b)}")
elif operation ==4:
    print(f"Answer = {multiply(a, b)}")