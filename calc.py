print("Enter two number to Calculate")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operation = input("Enter the operation you want to perform (a:+, b:-, c:/, d:*): ")


if operation == 'a':
    result = num1 + num2
elif operation == 'b':
    result = num1 - num2
elif operation == 'c':
    result = num1 / num2
elif operation == 'd':
    result = num1 * num2

print("The result is:", result)