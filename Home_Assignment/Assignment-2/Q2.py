"""Write a program to implement separate functions for the following mathematical operations. Each function should take two user inputs as parameters, operate, and return the result. Display the results clearly with proper formatting.
    I. Addition
    II. Multiplication
    III. Division
    IV. Floor Division
    V. Exponentiation"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b if b != 0 else "undefined (division by zero)"

def modulus(a, b):
    return a % b if b != 0 else "undefined (division by zero)"

def power(a, b):
    return a ** b


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"""
   MATH OPERATIONS
  Addition       : {add(a, b)}
  Subtraction    : {subtract(a, b)}
  Multiplication : {multiply(a, b)}
  Division       : {divide(a, b)}
  Modulus        : {modulus(a, b)}
  Power          : {power(a, b)}"""
  )