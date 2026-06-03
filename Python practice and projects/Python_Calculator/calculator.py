"""This will take the first number from the user, it may be whole number or decimal number"""
num1 = float(input('Enter first num:'))

"""the user enter any of the operator"""
operator = input('Enter operator(+, -, *, /, **, %, //):')

"""This will take the second number from the user, it may be whole number or decimal number"""
num2 = float(input('Enter second num:'))

if operator == '+':
    print("num1 + num2= ", num1 + num2)

elif operator == '-':
    print("num1 - num2 = ", num1 - num2)

elif operator == '*':
    print("num1 * num2 = ", num1 * num2)

elif operator == '/':
    if num2 == 0:
        print("Undefined")
    else:
        print("num1 / num2 = ", num1 / num2) 

elif operator == '**':
    print("num1 ** num2 = ", num1 ** num2)

elif operator == '%':
    print("num1 % num2 = ", num1 % num2)

elif operator == '//':
    print("num1 // num2 = ", num1 // num2)

else:
    print('invalid operator')

# run in terminal by giving command python calculator.py 