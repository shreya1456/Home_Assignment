"""Write a program to compute the factorial of a number entered by the user. Ensure the
input is a valid positive integer. If the user enters anything else, display an error
message such as Invalid input! Please enter a positive integer."""

num = input("Enter a number: ")

if num.isdigit():
    num = int(num)
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    print("Factorial:", fact)
else:
    print("Invalid input! Please enter a positive integer.")
