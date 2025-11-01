
def Sum(num1, num2):
    return num1 + num2


def Minus(num1, num2):
    return num1 - num2


def Multiply(num1, num2):
    return num1 * num2


def Divide(num1, num2):
    return num1 / num2


def Calculate():

    while True:
        try:
            first_num = int(input("enter first number:"))
            second_num = int(input("enter second number:"))
        except ValueError as er:
            print("please enter valid numbers")

        operation = input("enter name of operation (sum , minus , ...)")

        if operation == "exit":
            print("good luck!")
            break

        elif operation == "sum":
            result = Sum(first_num, second_num)

        elif operation == "minus":
            result = Minus(first_num, second_num)

        elif operation == "multiply":
            result = Multiply(first_num, second_num)

        elif operation == "divide":
            result = Divide(first_num, second_num)

        else:
            print("unvalid operation")
            continue

        print(f'result :{result}')


Calculate()
