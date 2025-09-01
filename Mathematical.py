operands = input('Enter operands: ')
num1 = int(input('Enter First number: '))
num2 = int(input('Enter Second number: '))

if operands == '+':
    print(num1 + num2)
elif operands == '*':
    print(num1 * num2)
elif operands == '-':
    print(num1 - num2)
elif operands == '/':
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Error: Division by zero")
else:
    print("Invalid operator")
