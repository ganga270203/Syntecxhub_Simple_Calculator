import math

num1 = float (input("Enter the first number:"))
operator = input("Enter the operator you wish to perform (+,-,*,/):")
num2 = float(input("Enter the second number:"))

if operator == '+':
    result=num1+num2
elif operator == '-':
    result=num1-num2
elif operator == '*':
    result=num1*num2
elif operator == '/':
    result=num1/num2
else:
    print("Invalid Operator entered")

print("-" * 20)
print(f"{num1} {operator} {num2} = {result}")
print("-" * 20)