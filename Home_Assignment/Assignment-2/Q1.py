"""Write a program to create a function that accepts two integers and displays their sum, difference, product, quotient values."""

def calculate(a, b):
    print(f"Sum: {a + b}")
    print(f"Difference: {a - b}")
    print(f"Product: {a * b}")
    print(f"Quotient: {a / b if b != 0 else 'undefined (division by zero)'}")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

calculate(a, b)
