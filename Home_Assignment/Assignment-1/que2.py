"""Write a program to take two integer inputs from the user and display the results of the
following operations in a clean format
I. Addition
II. Multiplication
III. Division
IV. Modulus (remainder)
V. Exponentiation """

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("\nResults:")
print("Addition:", a + b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Modulus:", a % b)
else:
    print("Division: Not possible (division by zero)")
    print("Modulus: Not possible")

print("Exponentiation:", a ** b)